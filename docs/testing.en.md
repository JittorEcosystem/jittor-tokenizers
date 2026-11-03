# Testing and acceptance

[中文](testing.md) · [English](testing.en.md)

```bash
python tools/run_host_tests.py
python tools/provenance.py
python tools/catalog.py
python tools/support_matrix.py
python tools/run_upstream_tests.py --backend host --suite offline --evidence "$STATE/official-host.json"
```

Official tests execute from an external temporary tree with original conftest, pytest configuration and fixtures. Suites are offline and reject network connections. Positional official paths or nodes replace the default selection. Complete installed wheel payload is checked before and after execution.

The complete official suite (17 test files) runs with `--suite full --data "$STATE/official-test-data"`; `--data` copies pre-downloaded official test data into the isolated `tests/data`, so upstream fixtures need no network. The full suite also requires `pytest-asyncio` for the asynchronous tokenizer API tests.

Data and Rust tokenization assertions are recorded as Host results. Tensor acceptance requires Jittor Tensor ownership, fixed core/compat source files, explicit device placement, zero fallback and an independent native PyTorch reference.

```bash
# Independent native reference environment:
python -m pip install torch==2.11.0 --index-url https://download.pytorch.org/whl/cpu
python tools/run_example.py --backend torch --evidence "$STATE/example-torch.json"
```

Declare the representative script, input, dtype, device, tolerances and target level before execution. L1 checks execution; L2 compares outputs/state and relevant gradients under identical configurations; L3 checks multi-step state and save/reload; L4 uses realistic sizes, synchronized warmup and speed/peak-memory thresholds. Backward is not applicable to pure data/tokenization and its reason belongs in the configuration record.

## Official examples

```bash
python tools/run_official_example.py --task bindings/python/examples/train_bert_wordpiece.py \
  --backend jittor --fixtures "$STATE/fixtures" --evidence "$STATE/wordpiece.json"
```

`--task` selects a hash-locked official example; the script runs unchanged in an isolated tree outside the checkout. Notebook shell cells run as written, and every fixture that mirrors an official file is checked against its published SHA256 before execution. Fixtures must provide `corpus.txt`, `bert-base-uncased-vocab.txt`, `gpt2-vocab.json`, `gpt2-merges.txt`, `roberta-base-vocab.json` and `roberta-base-merges.txt`; the `gpt2` configuration also needs the `gpt2` tokenizer in the offline Hugging Face cache. The visualizer notebook uses the official fixed `/tmp` paths. `--update-results` writes a verified record, including Jittor tensor ownership and fallback counters, to `support/results.json`.

Recorded CPU configuration: 71 official normalization, pre-tokenization and decoding tests pass. The local WordLevel example produces the same fixed token IDs and a 2×2 int64 tensor in independent native PyTorch and Jittor environments.
