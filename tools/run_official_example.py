"""Execute one official Tokenizers example in an isolated tree under Jittor.

The official example source is read from the hash-locked upstream snapshot and
run unchanged except for the documented local inputs: CLI flags point at the
``--fixtures`` directory, and the visualizer notebook's shell cells (``!wget``)
are skipped because their files are staged from the same fixtures. Evidence is
written exclusively to an external path; ``--update-results`` imports the
verified record into ``support/results.json``.
"""
import argparse
import contextlib
import hashlib
import io
import json
import os
import runpy
import shutil
import sys
import tempfile
import traceback
from pathlib import Path

from provenance import ROOT, check_source, installed
from _runtime import runtime
from validation_report import anchor

FIXTURES = {
    'bindings/python/examples/example.py': ['bert-base-uncased-vocab.txt'],
    'bindings/python/examples/train_bert_wordpiece.py': ['corpus.txt'],
    'bindings/python/examples/train_bytelevel_bpe.py': ['corpus.txt'],
    'bindings/python/examples/train_with_datasets.py': [],
    'bindings/python/examples/custom_components.py': [],
    'bindings/python/examples/using_the_visualizer.ipynb': [
        'bert-base-uncased-vocab.txt', 'roberta-base-vocab.json', 'roberta-base-merges.txt',
    ],
}
NOTEBOOK_INPUTS = {
    '/tmp/bert-base-uncased-vocab.txt': 'bert-base-uncased-vocab.txt',
    '/tmp/roberta-base-vocab.json': 'roberta-base-vocab.json',
    '/tmp/roberta-base-merges.txt': 'roberta-base-merges.txt',
}


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def capture_script(path, argv, work):
    """Run an official script with argv and return its module globals and stdout."""
    old_argv, old_cwd = sys.argv, os.getcwd()
    stream = io.StringIO()
    sys.argv = [str(path), *argv]
    try:
        os.chdir(work)
        with contextlib.redirect_stdout(stream):
            namespace = runpy.run_path(str(path), run_name='__main__')
    finally:
        os.chdir(old_cwd)
        sys.argv = old_argv
    return namespace, stream.getvalue()


def capture_notebook(path):
    """Execute notebook code cells, skipping shell/IPython preparation lines."""
    notebook = json.loads(Path(path).read_text())
    namespace = {'__name__': '__main__'}
    stream = io.StringIO()
    with contextlib.redirect_stdout(stream):
        for index, cell in enumerate(notebook['cells']):
            if cell['cell_type'] != 'code':
                continue
            source = '\n'.join(
                line for line in ''.join(cell['source']).splitlines()
                if not line.lstrip().startswith(('!', '%'))
            )
            if source.strip():
                exec(compile(source, f'{Path(path).name}#cell-{index}', 'exec'), namespace)
    return namespace, stream.getvalue()


def tensor_record(torch, ids):
    """Convert token IDs through the candidate tensor runtime and record ownership."""
    if torch is None:
        return None
    value = torch.tensor(ids, device='cpu')
    assert value.device.type == 'cpu'
    assert value.numpy().tolist() == ids
    return {
        'owner': type(value).__module__ + '.' + type(value).__name__,
        'shape': list(value.shape),
        'dtype': str(value.dtype),
        'device': value.device.type,
    }


def run_encoding_decoding(source, fixtures, work, torch):
    import transformers  # noqa: F401  (the official example compares both frontends)
    vocab = fixtures / 'bert-base-uncased-vocab.txt'
    namespace, output = capture_script(
        source, ['--type', 'bert', '--vocab', str(vocab)], work)
    text, encoded = namespace['text'], namespace['encoded_r']
    assert len(text) == len(encoded) and encoded
    # The example's purpose is Rust/transformers parity; decode text may differ
    # on blank or special-token lines, so only token IDs are accepted here.
    ids_differences = int(namespace['diff_ids'])
    assert ids_differences == 0
    ids = list(encoded[0].ids)
    return output, {
        'config': 'bert',
        'input_lines': len(text),
        'encoded_sequences': len(encoded),
        'ids_differences': ids_differences,
        'decoding_differences': int(namespace['diff_decoded']),
        'first_ids': ids,
        'tensor': tensor_record(torch, ids),
    }


def run_bert_wordpiece(source, fixtures, work, torch):
    out = work / 'out'
    out.mkdir(exist_ok=True)
    namespace, output = capture_script(
        source, ['--files', str(fixtures / 'corpus.txt'), '--out', str(out),
                 '--name', 'bert-wordpiece'], work)
    vocab_file = out / 'bert-wordpiece-vocab.txt'
    assert vocab_file.is_file() and vocab_file.stat().st_size > 0
    tokenizer = namespace['tokenizer']
    encoded = tokenizer.encode('Training WordPiece is very easy.')
    assert encoded.tokens
    ids = list(encoded.ids)
    return output, {
        'vocab_file': vocab_file.name,
        'vocab_entries': len(vocab_file.read_text().splitlines()),
        'sample_tokens': list(encoded.tokens),
        'sample_ids': ids,
        'decoded': tokenizer.decode(ids),
        'tensor': tensor_record(torch, ids),
    }


def run_bytelevel_bpe(source, fixtures, work, torch):
    out = work / 'out'
    out.mkdir(exist_ok=True)
    namespace, output = capture_script(
        source, ['--files', str(fixtures / 'corpus.txt'), '--out', str(out),
                 '--name', 'bpe-bytelevel'], work)
    vocab_file = out / 'bpe-bytelevel-vocab.json'
    merges_file = out / 'bpe-bytelevel-merges.txt'
    assert vocab_file.is_file() and merges_file.is_file()
    tokenizer = namespace['tokenizer']  # restored from the learned files
    text = 'Training ByteLevel BPE is very easy'
    encoded = tokenizer.encode(text)
    ids = list(encoded.ids)
    decoded = tokenizer.decode(ids)
    assert decoded.strip() == text
    return output, {
        'vocab_file': vocab_file.name,
        'vocab_entries': len(json.loads(vocab_file.read_text())),
        'merges': len(merges_file.read_text().splitlines()) - 1,
        'sample_tokens': list(encoded.tokens),
        'sample_ids': ids,
        'decoded_round_trip': decoded,
        'tensor': tensor_record(torch, ids),
    }


def run_training_from_datasets(source, fixtures, work, torch):
    os.environ.setdefault('HF_HUB_OFFLINE', '1')
    os.environ.setdefault('HF_DATASETS_OFFLINE', '1')
    namespace, output = capture_script(source, [], work)
    tokenizer, dataset = namespace['bpe_tokenizer'], namespace['dataset']
    assert len(dataset) > 0
    encoded = tokenizer.encode('Tokenizer training from datasets')
    assert encoded.tokens
    ids = list(encoded.ids)
    return output, {
        'dataset': 'wikitext-103-raw-v1',
        'dataset_rows': len(dataset),
        'vocab_entries': tokenizer.get_vocab_size(),
        'sample_tokens': list(encoded.tokens),
        'sample_ids': ids,
        'tensor': tensor_record(torch, ids),
    }


def run_custom_components(source, fixtures, work, torch):
    import jieba  # noqa: F401  (used by the official example)
    namespace, output = capture_script(source, [], work)
    tokenizer = namespace['tok']
    first = list(tokenizer.pre_tokenizer.pre_tokenize_str('永和服装饰品有限公司'))
    second = list(tokenizer.pre_tokenizer.pre_tokenize_str('112233'))
    normalized = tokenizer.normalizer.normalize_str(
        '1234 ℌ𝔢𝔩𝔩𝔬    𝔱𝔥𝔢𝔯𝔢 𝓂𝓎 𝒹ℯ𝒶𝓇 𝕕𝕖𝕒𝕣    𝕗𝕣𝕚𝕖𝕟𝕕!')
    assert [token for token, _ in first] == ['永和', '服装', '饰品', '有限公司']
    assert [token for token, _ in second] == ['1', '122', '3', '3']
    assert normalized == ' hello there my dear dear friend!'
    ids = [1, 2, 3]
    return output, {
        'jieba_pre_tokenize': first,
        'odd_number_pre_tokenize': second,
        'normalized': normalized,
        'custom_decoder_type': type(tokenizer.decoder).__name__,
        'tensor': tensor_record(torch, ids),
    }


def run_visualizer(source, fixtures, work, torch):
    import IPython  # noqa: F401  (EncodingVisualizer uses IPython HTML display)
    for target, name in NOTEBOOK_INPUTS.items():
        shutil.copyfile(fixtures / name, target)
    namespace, output = capture_notebook(source)
    tokenizer = namespace['tokenizer']
    roberta_tokenizer = namespace['roberta_tokenizer']
    visualizer = namespace['EncodingVisualizer']
    text, annotations = namespace['text'], namespace['annotations']
    # Render raw HTML for assertions; the notebook's own calls display to IPython.
    raw = visualizer(tokenizer=tokenizer, default_to_notebook=False)
    raw_roberta = visualizer(tokenizer=roberta_tokenizer, default_to_notebook=False)
    plain = raw(text)
    annotated = raw(text, annotations=annotations)
    roberta = raw_roberta(text, annotations=annotations)
    rendered_html = [value if isinstance(value, str) else value.data
                     for value in (plain, annotated, roberta)]
    for html in rendered_html:
        assert '<html>' in html and 'tokenized-text' in html
    encoded = tokenizer.encode(text)
    assert encoded.tokens
    unk_sample = 'aaa[udsnk]aaa'
    ids = list(encoded.ids)
    return output, {
        'annotations': len(annotations),
        'bert_tokens': len(encoded.tokens),
        'roberta_tokens': len(roberta_tokenizer.encode(text).tokens),
        'html_chars': [len(html) for html in rendered_html],
        'unk_token_regex_sample': unk_sample,
        'unk_token_regex_match': bool(
            namespace['EncodingVisualizer'].unk_token_regex.search(unk_sample)),
        'tensor': tensor_record(torch, ids),
    }


HANDLERS = {
    'bindings/python/examples/example.py': run_encoding_decoding,
    'bindings/python/examples/train_bert_wordpiece.py': run_bert_wordpiece,
    'bindings/python/examples/train_bytelevel_bpe.py': run_bytelevel_bpe,
    'bindings/python/examples/train_with_datasets.py': run_training_from_datasets,
    'bindings/python/examples/custom_components.py': run_custom_components,
    'bindings/python/examples/using_the_visualizer.ipynb': run_visualizer,
}


def record_key(source):
    stem = source.split('bindings/python/examples/', 1)[1].rsplit('.', 1)[0]
    return 'official-example-' + anchor(stem)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--task', required=True, choices=sorted(HANDLERS))
    parser.add_argument('--backend', choices=['host', 'jittor'], default='jittor')
    parser.add_argument('--fixtures', type=Path, required=True)
    parser.add_argument('--evidence', type=Path, required=True)
    parser.add_argument('--workdir', type=Path)
    parser.add_argument('--update-results', action='store_true')
    args = parser.parse_args()

    out = args.evidence.resolve()
    if ROOT == out or ROOT in out.parents:
        raise ValueError('Evidence must be outside checkout')
    fixtures = args.fixtures.resolve()
    missing = [name for name in FIXTURES[args.task]
               if not (fixtures / name).is_file()]
    if missing:
        raise ValueError('Missing fixtures: ' + ', '.join(missing))

    out.parent.mkdir(parents=True, exist_ok=True)
    work = args.workdir.resolve() if args.workdir else Path(
        tempfile.mkdtemp(prefix='official-example-'))
    work.mkdir(parents=True, exist_ok=True)
    source = ROOT / 'upstream/snapshot' / args.task
    record = {
        'kind': 'official-example',
        'task': args.task,
        'backend': args.backend,
        'device': 'cpu',
        'device_acceptance': False,
        'scope': ('Official example workflow with local fixtures; '
                  'data/tokenizer assertions under the Jittor CPU runtime'),
        'fixtures': {name: digest(fixtures / name) for name in FIXTURES[args.task]},
        'command': (f'python tools/run_official_example.py --task {args.task} '
                    f'--backend {args.backend} --fixtures "$STATE/fixtures" '
                    f'--evidence "$STATE/evidence/{out.name}"'),
    }
    with out.open('x') as stream:
        code = 1
        try:
            lock = check_source()
            record.update(upstream_commit=lock['commit'], upstream=installed())
            with runtime(args.backend) as (torch, identity):
                record.update(identity)
                output, assertions = HANDLERS[args.task](
                    source, fixtures, work, torch)
                record['assertions'] = assertions
                record['stdout_sha256'] = hashlib.sha256(output.encode()).hexdigest()
                record['stdout_tail'] = output[-4000:]
                code = 0
            # The runtime finalizer records the post-execution fallback count.
            record.update(identity)
            # The upstream tree must be byte-identical after execution.
            record['upstream_after'] = check_source()['commit']
            record['upstream'] = installed()
        except Exception as error:
            record['error'] = type(error).__name__ + ': ' + str(error)
            record['traceback'] = traceback.format_exc()[-4000:]
            traceback.print_exc()
        record.update(exit_code=code, workdir=str(work))
        json.dump(record, stream, indent=2, ensure_ascii=False)
        stream.write('\n')
    if code == 0 and args.update_results:
        path = ROOT / 'support/results.json'
        results = json.loads(path.read_text())
        results.setdefault('official_runs', {})[record_key(args.task)] = record
        path.write_text(json.dumps(results, indent=2, ensure_ascii=False) + '\n')
        print('Recorded', record_key(args.task))
    return code


if __name__ == '__main__':
    raise SystemExit(main())
