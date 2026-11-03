# Validation records

[中文](validation.md) · [English](validation.en.md)

Tasks are ordered by recommended implementation priority; start from the top. Representative configurations and results by task and device.

[Support matrix](support.en.md) · [Testing](testing.en.md)

<a id="unit-tests"></a>

## Unit tests

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | test:bindings/python/tests/bindings/test_decoders.py; scope: Official offline suite: 71 tests in normalizers, pre-tokenizers and decoders | Partially verified | [Execution summary](#execution-official-jittor-offline) | 14 of 17 official test files are outside the default offline suite (models, trainers, serialization, documentation, implementations) |
| CPU | test:bindings/python/tests/bindings/test_normalizers.py; scope: Official offline suite: 71 tests in normalizers, pre-tokenizers and decoders | Partially verified | [Execution summary](#execution-official-jittor-offline) | 14 of 17 official test files are outside the default offline suite (models, trainers, serialization, documentation, implementations) |
| CPU | test:bindings/python/tests/bindings/test_pre_tokenizers.py; scope: Official offline suite: 71 tests in normalizers, pre-tokenizers and decoders | Partially verified | [Execution summary](#execution-official-jittor-offline) | 14 of 17 official test files are outside the default offline suite (models, trainers, serialization, documentation, implementations) |
| NVIDIA / CUDA | All 17 cases; scope: 主机侧文本/分词工作流，官方 guide 不涉及张量设备放置 / Host-side text/tokenization workflow; the official guide documents no tensor device placement | Not applicable | — | Other configurations |
| AMD / ROCm | All 17 cases; scope: 主机侧文本/分词工作流，官方 guide 不涉及张量设备放置 / Host-side text/tokenization workflow; the official guide documents no tensor device placement | Not applicable | — | Other configurations |
| Ascend | All 17 cases; scope: 主机侧文本/分词工作流，官方 guide 不涉及张量设备放置 / Host-side text/tokenization workflow; the official guide documents no tensor device placement | Not applicable | — | Other configurations |

<a id="bindings-python-examples-example-py"></a>

## Token encoding and decoding

[Official task](https://github.com/huggingface/tokenizers/blob/f383101a26663708484cac0727792aad74f78234/bindings/python/examples/example.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | example:bindings/python/examples/example.py; scope: BERT and GPT-2 configurations on 22 fixed lines; 0 token-ID differences each; GPT-2 decode 0 differences | Partially verified | [Execution summary](#execution-official-example-example) | BERT decode text differs from transformers on 4/22 lines (9, 15, 18, 20): the Rust WordPiece decoder leaves apostrophe splits (aren ' t) that transformers clean-up joins (aren't); upstream decoder semantics, not a Jittor defect |
| NVIDIA / CUDA | example:bindings/python/examples/example.py; scope: 主机侧文本/分词工作流，官方 guide 不涉及张量设备放置 / Host-side text/tokenization workflow; the official guide documents no tensor device placement | Not applicable | — | Other configurations |
| AMD / ROCm | example:bindings/python/examples/example.py; scope: 主机侧文本/分词工作流，官方 guide 不涉及张量设备放置 / Host-side text/tokenization workflow; the official guide documents no tensor device placement | Not applicable | — | Other configurations |
| Ascend | example:bindings/python/examples/example.py; scope: 主机侧文本/分词工作流，官方 guide 不涉及张量设备放置 / Host-side text/tokenization workflow; the official guide documents no tensor device placement | Not applicable | — | Other configurations |

<a id="bindings-python-examples-train-bert-wordpiece-py"></a>

## WordPiece tokenizer training

[Official task](https://github.com/huggingface/tokenizers/blob/f383101a26663708484cac0727792aad74f78234/bindings/python/examples/train_bert_wordpiece.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | example:bindings/python/examples/train_bert_wordpiece.py; scope: WordPiece training on fixtures/corpus.txt; saved vocab reloads and encodes identically | Verified | [Execution summary](#execution-official-example-train-bert-wordpiece) | Other configurations |
| NVIDIA / CUDA | example:bindings/python/examples/train_bert_wordpiece.py; scope: 主机侧文本/分词工作流，官方 guide 不涉及张量设备放置 / Host-side text/tokenization workflow; the official guide documents no tensor device placement | Not applicable | — | Other configurations |
| AMD / ROCm | example:bindings/python/examples/train_bert_wordpiece.py; scope: 主机侧文本/分词工作流，官方 guide 不涉及张量设备放置 / Host-side text/tokenization workflow; the official guide documents no tensor device placement | Not applicable | — | Other configurations |
| Ascend | example:bindings/python/examples/train_bert_wordpiece.py; scope: 主机侧文本/分词工作流，官方 guide 不涉及张量设备放置 / Host-side text/tokenization workflow; the official guide documents no tensor device placement | Not applicable | — | Other configurations |

<a id="bindings-python-examples-train-bytelevel-bpe-py"></a>

## Byte-level BPE tokenizer training

[Official task](https://github.com/huggingface/tokenizers/blob/f383101a26663708484cac0727792aad74f78234/bindings/python/examples/train_bytelevel_bpe.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | example:bindings/python/examples/train_bytelevel_bpe.py; scope: Byte-level BPE training on fixtures/corpus.txt; saved vocab/merges reload and decode round trip | Verified | [Execution summary](#execution-official-example-train-bytelevel-bpe) | Other configurations |
| NVIDIA / CUDA | example:bindings/python/examples/train_bytelevel_bpe.py; scope: 主机侧文本/分词工作流，官方 guide 不涉及张量设备放置 / Host-side text/tokenization workflow; the official guide documents no tensor device placement | Not applicable | — | Other configurations |
| AMD / ROCm | example:bindings/python/examples/train_bytelevel_bpe.py; scope: 主机侧文本/分词工作流，官方 guide 不涉及张量设备放置 / Host-side text/tokenization workflow; the official guide documents no tensor device placement | Not applicable | — | Other configurations |
| Ascend | example:bindings/python/examples/train_bytelevel_bpe.py; scope: 主机侧文本/分词工作流，官方 guide 不涉及张量设备放置 / Host-side text/tokenization workflow; the official guide documents no tensor device placement | Not applicable | — | Other configurations |

<a id="bindings-python-examples-train-with-datasets-py"></a>

## Tokenizer training from datasets

[Official task](https://github.com/huggingface/tokenizers/blob/f383101a26663708484cac0727792aad74f78234/bindings/python/examples/train_with_datasets.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | example:bindings/python/examples/train_with_datasets.py; scope: BPE training on the official wikitext-103-raw-v1 train split (1,801,350 rows); sample encode | Verified | [Execution summary](#execution-official-example-train-with-datasets) | Other configurations |
| NVIDIA / CUDA | example:bindings/python/examples/train_with_datasets.py; scope: 主机侧文本/分词工作流，官方 guide 不涉及张量设备放置 / Host-side text/tokenization workflow; the official guide documents no tensor device placement | Not applicable | — | Other configurations |
| AMD / ROCm | example:bindings/python/examples/train_with_datasets.py; scope: 主机侧文本/分词工作流，官方 guide 不涉及张量设备放置 / Host-side text/tokenization workflow; the official guide documents no tensor device placement | Not applicable | — | Other configurations |
| Ascend | example:bindings/python/examples/train_with_datasets.py; scope: 主机侧文本/分词工作流，官方 guide 不涉及张量设备放置 / Host-side text/tokenization workflow; the official guide documents no tensor device placement | Not applicable | — | Other configurations |

<a id="bindings-python-examples-custom-components-py"></a>

## Custom components

[Official task](https://github.com/huggingface/tokenizers/blob/f383101a26663708484cac0727792aad74f78234/bindings/python/examples/custom_components.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | example:bindings/python/examples/custom_components.py; scope: Jieba custom pre-tokenizer and NFKC/lowercase normalizer verified on the example inputs | Partially verified | [Execution summary](#execution-official-example-custom-components) | The upstream CustomDecoder implements decode(), but tokenizers 0.22 calls decode_chain() on custom decoders; the attached decoder raises AttributeError (upstream example limitation) |
| NVIDIA / CUDA | example:bindings/python/examples/custom_components.py; scope: 主机侧文本/分词工作流，官方 guide 不涉及张量设备放置 / Host-side text/tokenization workflow; the official guide documents no tensor device placement | Not applicable | — | Other configurations |
| AMD / ROCm | example:bindings/python/examples/custom_components.py; scope: 主机侧文本/分词工作流，官方 guide 不涉及张量设备放置 / Host-side text/tokenization workflow; the official guide documents no tensor device placement | Not applicable | — | Other configurations |
| Ascend | example:bindings/python/examples/custom_components.py; scope: 主机侧文本/分词工作流，官方 guide 不涉及张量设备放置 / Host-side text/tokenization workflow; the official guide documents no tensor device placement | Not applicable | — | Other configurations |

<a id="bindings-python-examples-using-the-visualizer-ipynb"></a>

## Tokenization and annotation visualization

[Official task](https://github.com/huggingface/tokenizers/blob/f383101a26663708484cac0727792aad74f78234/bindings/python/examples/using_the_visualizer.ipynb)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | example:bindings/python/examples/using_the_visualizer.ipynb; scope: Official notebook executed including its wget cells (official SHA256 inputs); BERT/RoBERTa HTML and annotation assertions | Verified | [Execution summary](#execution-official-example-using-the-visualizer) | Other configurations |
| NVIDIA / CUDA | example:bindings/python/examples/using_the_visualizer.ipynb; scope: 主机侧文本/分词工作流，官方 guide 不涉及张量设备放置 / Host-side text/tokenization workflow; the official guide documents no tensor device placement | Not applicable | — | Other configurations |
| AMD / ROCm | example:bindings/python/examples/using_the_visualizer.ipynb; scope: 主机侧文本/分词工作流，官方 guide 不涉及张量设备放置 / Host-side text/tokenization workflow; the official guide documents no tensor device placement | Not applicable | — | Other configurations |
| Ascend | example:bindings/python/examples/using_the_visualizer.ipynb; scope: 主机侧文本/分词工作流，官方 guide 不涉及张量设备放置 / Host-side text/tokenization workflow; the official guide documents no tensor device placement | Not applicable | — | Other configurations |

<a id="execution-results"></a>

## Execution summaries

<a id="execution-official-host-offline"></a>

### official-host-offline

| Field | Recorded value |
|---|---|
| backend | host |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 71 |
| call_results | passed: 71 |
| versions |  |
| upstream_commit | f383101a26663708484cac0727792aad74f78234 |
| framework_source_commit | — |
| fallback_before | — |
| fallback_after | — |
| tensor_owner | — |
| device_acceptance | False |
| placement_scope | — |
| scope | Host data/tokenizer assertions |
| selection | tests/bindings/test_normalizers.py, tests/bindings/test_pre_tokenizers.py, tests/bindings/test_decoders.py |
| assertions | — |
| upstream | version: 0.22.2; wheel_sha256: 369cc9fc8cc10cb24143873a0d95438bb8ee257bb80c71989e3ee290e8d72c67; payload_sha256: 72d286b86be6a4952742bd1f9db4c8af0829e2cf19bec6292ce4f676d4e8db17 |
| setup_results | passed: 71 |
| command | — |
| error | — |

Original selected nodes:

- `tests/bindings/test_normalizers.py::TestBertNormalizer::test_instantiate`
- `tests/bindings/test_normalizers.py::TestBertNormalizer::test_strip_accents`
- `tests/bindings/test_normalizers.py::TestBertNormalizer::test_handle_chinese_chars`
- `tests/bindings/test_normalizers.py::TestBertNormalizer::test_clean_text`
- `tests/bindings/test_normalizers.py::TestBertNormalizer::test_lowercase`
- `tests/bindings/test_normalizers.py::TestBertNormalizer::test_can_modify`
- `tests/bindings/test_normalizers.py::TestSequence::test_instantiate`
- `tests/bindings/test_normalizers.py::TestSequence::test_can_make_sequences`
- `tests/bindings/test_normalizers.py::TestSequence::test_set_item`
- `tests/bindings/test_normalizers.py::TestSequence::test_item_getters_and_setters`
- `tests/bindings/test_normalizers.py::TestLowercase::test_instantiate`
- `tests/bindings/test_normalizers.py::TestLowercase::test_lowercase`
- `tests/bindings/test_normalizers.py::TestStrip::test_instantiate`
- `tests/bindings/test_normalizers.py::TestStrip::test_left_strip`
- `tests/bindings/test_normalizers.py::TestStrip::test_right_strip`
- `tests/bindings/test_normalizers.py::TestStrip::test_full_strip`
- `tests/bindings/test_normalizers.py::TestStrip::test_can_modify`
- `tests/bindings/test_normalizers.py::TestPrepend::test_instantiate`
- `tests/bindings/test_normalizers.py::TestPrepend::test_prepend`
- `tests/bindings/test_normalizers.py::TestPrepend::test_can_modify`
- `tests/bindings/test_normalizers.py::TestCustomNormalizer::test_instantiate`
- `tests/bindings/test_normalizers.py::TestCustomNormalizer::test_normalizer_interface`
- `tests/bindings/test_pre_tokenizers.py::TestByteLevel::test_instantiate`
- `tests/bindings/test_pre_tokenizers.py::TestByteLevel::test_has_alphabet`
- `tests/bindings/test_pre_tokenizers.py::TestByteLevel::test_can_modify`
- `tests/bindings/test_pre_tokenizers.py::TestByteLevel::test_manual_reload`
- `tests/bindings/test_pre_tokenizers.py::TestSplit::test_instantiate`
- `tests/bindings/test_pre_tokenizers.py::TestWhitespace::test_instantiate`
- `tests/bindings/test_pre_tokenizers.py::TestWhitespaceSplit::test_instantiate`
- `tests/bindings/test_pre_tokenizers.py::TestBertPreTokenizer::test_instantiate`
- `tests/bindings/test_pre_tokenizers.py::TestMetaspace::test_instantiate`
- `tests/bindings/test_pre_tokenizers.py::TestMetaspace::test_can_modify`
- `tests/bindings/test_pre_tokenizers.py::TestCharDelimiterSplit::test_instantiate`
- `tests/bindings/test_pre_tokenizers.py::TestCharDelimiterSplit::test_can_modify`
- `tests/bindings/test_pre_tokenizers.py::TestPunctuation::test_instantiate`
- `tests/bindings/test_pre_tokenizers.py::TestSequence::test_instantiate`
- `tests/bindings/test_pre_tokenizers.py::TestSequence::test_bert_like`
- `tests/bindings/test_pre_tokenizers.py::TestSequence::test_set_item`
- `tests/bindings/test_pre_tokenizers.py::TestSequence::test_item_getters_and_setters`
- `tests/bindings/test_pre_tokenizers.py::TestDigits::test_instantiate`
- `tests/bindings/test_pre_tokenizers.py::TestDigits::test_can_modify`
- `tests/bindings/test_pre_tokenizers.py::TestFixedLength::test_instantiate`
- `tests/bindings/test_pre_tokenizers.py::TestFixedLength::test_pre_tokenize_str`
- `tests/bindings/test_pre_tokenizers.py::TestUnicodeScripts::test_instantiate`
- `tests/bindings/test_pre_tokenizers.py::TestCustomPreTokenizer::test_instantiate`
- `tests/bindings/test_pre_tokenizers.py::TestCustomPreTokenizer::test_camel_case`
- `tests/bindings/test_decoders.py::TestByteLevel::test_instantiate`
- `tests/bindings/test_decoders.py::TestByteLevel::test_decoding`
- `tests/bindings/test_decoders.py::TestByteLevel::test_manual_reload`
- `tests/bindings/test_decoders.py::TestReplace::test_instantiate`
- `tests/bindings/test_decoders.py::TestReplace::test_decoding`
- `tests/bindings/test_decoders.py::TestWordPiece::test_instantiate`
- `tests/bindings/test_decoders.py::TestWordPiece::test_decoding`
- `tests/bindings/test_decoders.py::TestWordPiece::test_can_modify`
- `tests/bindings/test_decoders.py::TestByteFallback::test_instantiate`
- `tests/bindings/test_decoders.py::TestByteFallback::test_decoding`
- `tests/bindings/test_decoders.py::TestFuse::test_instantiate`
- `tests/bindings/test_decoders.py::TestFuse::test_decoding`
- `tests/bindings/test_decoders.py::TestStrip::test_instantiate`
- `tests/bindings/test_decoders.py::TestStrip::test_decoding`
- `tests/bindings/test_decoders.py::TestMetaspace::test_instantiate`
- `tests/bindings/test_decoders.py::TestMetaspace::test_decoding`
- `tests/bindings/test_decoders.py::TestMetaspace::test_can_modify`
- `tests/bindings/test_decoders.py::TestBPEDecoder::test_instantiate`
- `tests/bindings/test_decoders.py::TestBPEDecoder::test_decoding`
- `tests/bindings/test_decoders.py::TestBPEDecoder::test_can_modify`
- `tests/bindings/test_decoders.py::TestCTCDecoder::test_instantiate`
- `tests/bindings/test_decoders.py::TestCTCDecoder::test_decoding`
- `tests/bindings/test_decoders.py::TestCTCDecoder::test_can_modify`
- `tests/bindings/test_decoders.py::TestSequenceDecoder::test_instantiate`
- `tests/bindings/test_decoders.py::TestSequenceDecoder::test_decoding`

<a id="execution-local-example-native-torch"></a>

### local-example-native-torch

| Field | Recorded value |
|---|---|
| backend | torch |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions | torch_version: 2.11.0+cpu |
| upstream_commit | f383101a26663708484cac0727792aad74f78234 |
| framework_source_commit | — |
| fallback_before | — |
| fallback_after | — |
| tensor_owner | native torch |
| device_acceptance | False |
| placement_scope | — |
| scope | — |
| selection | — |
| assertions | task: encode-to-tensor; expected_shape: 2, 2; dtype: torch.int64; device: cpu |
| upstream | version: 0.22.2; wheel_sha256: 369cc9fc8cc10cb24143873a0d95438bb8ee257bb80c71989e3ee290e8d72c67; payload_sha256: 72d286b86be6a4952742bd1f9db4c8af0829e2cf19bec6292ce4f676d4e8db17 |
| setup_results |  |
| command | — |
| error | — |

Original selected nodes:


<a id="execution-local-example-jittor"></a>

### local-example-jittor

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | f383101a26663708484cac0727792aad74f78234 |
| framework_source_commit | 0a23c2410cf3571e15200466b4caf4019f90d8cf |
| fallback_before | 0 |
| fallback_after | 0 |
| tensor_owner | jittor.Var |
| device_acceptance | False |
| placement_scope | — |
| scope | — |
| selection | — |
| assertions | task: encode-to-tensor; expected_shape: 2, 2; dtype: torch.int64; device: cpu |
| upstream | version: 0.22.2; wheel_sha256: 369cc9fc8cc10cb24143873a0d95438bb8ee257bb80c71989e3ee290e8d72c67; payload_sha256: 72d286b86be6a4952742bd1f9db4c8af0829e2cf19bec6292ce4f676d4e8db17 |
| setup_results |  |
| command | — |
| error | — |

Original selected nodes:


<a id="execution-official-example-example"></a>

### official-example-example

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | f383101a26663708484cac0727792aad74f78234 |
| framework_source_commit | 0a23c2410cf3571e15200466b4caf4019f90d8cf |
| fallback_before | 0 |
| fallback_after | 0 |
| tensor_owner | jittor.Var |
| device_acceptance | False |
| placement_scope | — |
| scope | Official example workflow with local fixtures; data/tokenizer assertions under the Jittor CPU runtime |
| selection | — |
| assertions | configs: bert: input_lines: 22; encoded_sequences: 22; ids_differences: 0; decoding_differences: 4; decoding_difference_lines: 9, 15, 18, 20; sample_line: 1; sample_ids: 101, 1996, 16729, 1997, 18750, 1010, 2011, 5199, 12420, 102; tensor: owner: torch.Tensor; shape: 10; dtype: torch.int64; device: cpu; gpt2: input_lines: 22; encoded_sequences: 22; ids_differences: 0; decoding_differences: 0; decoding_difference_lines: —; sample_line: 1; sample_ids: 464, 14760, 286, 11361, 11, 416, 5045, 15722; tensor: owner: torch.Tensor; shape: 8; dtype: torch.int64; device: cpu |
| upstream | version: 0.22.2; wheel_sha256: 369cc9fc8cc10cb24143873a0d95438bb8ee257bb80c71989e3ee290e8d72c67; payload_sha256: 72d286b86be6a4952742bd1f9db4c8af0829e2cf19bec6292ce4f676d4e8db17 |
| setup_results |  |
| command | python tools/run_official_example.py --task bindings/python/examples/example.py --backend jittor --fixtures "$STATE/fixtures" --evidence "$STATE/evidence/official-example-example.json" |
| error | — |

Original selected nodes:


<a id="execution-official-example-train-bert-wordpiece"></a>

### official-example-train-bert-wordpiece

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | f383101a26663708484cac0727792aad74f78234 |
| framework_source_commit | 0a23c2410cf3571e15200466b4caf4019f90d8cf |
| fallback_before | 0 |
| fallback_after | 0 |
| tensor_owner | jittor.Var |
| device_acceptance | False |
| placement_scope | — |
| scope | Official example workflow with local fixtures; data/tokenizer assertions under the Jittor CPU runtime |
| selection | — |
| assertions | vocab_file: bert-wordpiece-vocab.txt; vocab_entries: 1434; sample_tokens: training, wordpiece, is, v, ##er, ##y, e, ##as, ##y, .; sample_ids: 626, 546, 333, 59, 112, 105, 42, 185, 105, 17; decoded: training wordpiece is very easy.; reload_ids_match: True; tensor: owner: torch.Tensor; shape: 10; dtype: torch.int64; device: cpu |
| upstream | version: 0.22.2; wheel_sha256: 369cc9fc8cc10cb24143873a0d95438bb8ee257bb80c71989e3ee290e8d72c67; payload_sha256: 72d286b86be6a4952742bd1f9db4c8af0829e2cf19bec6292ce4f676d4e8db17 |
| setup_results |  |
| command | python tools/run_official_example.py --task bindings/python/examples/train_bert_wordpiece.py --backend jittor --fixtures "$STATE/fixtures" --evidence "$STATE/evidence/official-example-train-bert-wordpiece.json" |
| error | — |

Original selected nodes:


<a id="execution-official-example-train-bytelevel-bpe"></a>

### official-example-train-bytelevel-bpe

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | f383101a26663708484cac0727792aad74f78234 |
| framework_source_commit | 0a23c2410cf3571e15200466b4caf4019f90d8cf |
| fallback_before | 0 |
| fallback_after | 0 |
| tensor_owner | jittor.Var |
| device_acceptance | False |
| placement_scope | — |
| scope | Official example workflow with local fixtures; data/tokenizer assertions under the Jittor CPU runtime |
| selection | — |
| assertions | vocab_file: bpe-bytelevel-vocab.json; vocab_entries: 1790; merges: 1531; sample_tokens: ĠT, rain, ing, ĠB, yte, Level, ĠBPE, Ġis, Ġ, ver, y, Ġe, as, y; sample_ids: 406, 428, 274, 850, 660, 753, 1663, 590, 223, 573, 91, 636, 360, 91; decoded_round_trip:  Training ByteLevel BPE is very easy; reload_ids_match: True; tensor: owner: torch.Tensor; shape: 14; dtype: torch.int64; device: cpu |
| upstream | version: 0.22.2; wheel_sha256: 369cc9fc8cc10cb24143873a0d95438bb8ee257bb80c71989e3ee290e8d72c67; payload_sha256: 72d286b86be6a4952742bd1f9db4c8af0829e2cf19bec6292ce4f676d4e8db17 |
| setup_results |  |
| command | python tools/run_official_example.py --task bindings/python/examples/train_bytelevel_bpe.py --backend jittor --fixtures "$STATE/fixtures" --evidence "$STATE/evidence/official-example-train-bytelevel-bpe.json" |
| error | — |

Original selected nodes:


<a id="execution-official-example-train-with-datasets"></a>

### official-example-train-with-datasets

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | f383101a26663708484cac0727792aad74f78234 |
| framework_source_commit | 0a23c2410cf3571e15200466b4caf4019f90d8cf |
| fallback_before | 0 |
| fallback_after | 0 |
| tensor_owner | jittor.Var |
| device_acceptance | False |
| placement_scope | — |
| scope | Official example workflow with local fixtures; data/tokenizer assertions under the Jittor CPU runtime |
| selection | — |
| assertions | dataset: wikitext-103-raw-v1; dataset_rows: 1801350; vocab_entries: 30000; sample_tokens: token, izer, training, from, dat, ase, ts; sample_ids: 27308, 13483, 6609, 4828, 13234, 5071, 4849; tensor: owner: torch.Tensor; shape: 7; dtype: torch.int64; device: cpu |
| upstream | version: 0.22.2; wheel_sha256: 369cc9fc8cc10cb24143873a0d95438bb8ee257bb80c71989e3ee290e8d72c67; payload_sha256: 72d286b86be6a4952742bd1f9db4c8af0829e2cf19bec6292ce4f676d4e8db17 |
| setup_results |  |
| command | python tools/run_official_example.py --task bindings/python/examples/train_with_datasets.py --backend jittor --fixtures "$STATE/fixtures" --evidence "$STATE/evidence/official-example-train-with-datasets.json" |
| error | — |

Original selected nodes:


<a id="execution-official-example-custom-components"></a>

### official-example-custom-components

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | f383101a26663708484cac0727792aad74f78234 |
| framework_source_commit | 0a23c2410cf3571e15200466b4caf4019f90d8cf |
| fallback_before | 0 |
| fallback_after | 0 |
| tensor_owner | jittor.Var |
| device_acceptance | False |
| placement_scope | — |
| scope | Official example workflow with local fixtures; data/tokenizer assertions under the Jittor CPU runtime |
| selection | — |
| assertions | jieba_pre_tokenize: 永和, 0, 2, 服装, 2, 4, 饰品, 4, 6, 有限公司, 6, 10; odd_number_pre_tokenize: 1, 0, 1, 122, 1, 4, 3, 4, 5, 3, 5, 6; normalized:  hello there my dear dear friend!; custom_decoder_type: Decoder; custom_decoder_output: —; custom_decoder_error: Exception: AttributeError: 'CustomDecoder' object has no attribute 'decode_chain'; tensor: owner: torch.Tensor; shape: 3; dtype: torch.int64; device: cpu |
| upstream | version: 0.22.2; wheel_sha256: 369cc9fc8cc10cb24143873a0d95438bb8ee257bb80c71989e3ee290e8d72c67; payload_sha256: 72d286b86be6a4952742bd1f9db4c8af0829e2cf19bec6292ce4f676d4e8db17 |
| setup_results |  |
| command | python tools/run_official_example.py --task bindings/python/examples/custom_components.py --backend jittor --fixtures "$STATE/fixtures" --evidence "$STATE/evidence/official-example-custom-components.json" |
| error | — |

Original selected nodes:


<a id="execution-official-example-using-the-visualizer"></a>

### official-example-using-the-visualizer

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | f383101a26663708484cac0727792aad74f78234 |
| framework_source_commit | 0a23c2410cf3571e15200466b4caf4019f90d8cf |
| fallback_before | 0 |
| fallback_after | 0 |
| tensor_owner | jittor.Var |
| device_acceptance | False |
| placement_scope | — |
| scope | Official example workflow with local fixtures; data/tokenizer assertions under the Jittor CPU runtime |
| selection | — |
| assertions | annotations: 9; bert_tokens: 114; roberta_tokens: 291; html_chars: 12928, 14143, 15227; shell_cells: wget https://s3.amazonaws.com/models.huggingface.co/bert/bert-base-uncased-vocab.txt -O /tmp/bert-base-uncased-vocab.txt, wget "https://s3.amazonaws.com/models.huggingface.co/bert/roberta-base-vocab.json" -O /tmp/roberta-base-vocab.json, wget "https://s3.amazonaws.com/models.huggingface.co/bert/roberta-base-merges.txt" -O /tmp/roberta-base-merges.txt; input_sha256: /tmp/bert-base-uncased-vocab.txt: 07eced375cec144d27c900241f3e339478dec958f92fddbc551f295c992038a3; /tmp/roberta-base-vocab.json: 9e7f63c2d15d666b52e21d250d2e513b87c9b713cfa6987a82ed89e5e6e50655; /tmp/roberta-base-merges.txt: 1ce1664773c50f3e0cc8842619a93edc4624525b728b188a9e0be33b7726adc5; unk_token_regex_sample: aaa[udsnk]aaa; unk_token_regex_match: False; tensor: owner: torch.Tensor; shape: 114; dtype: torch.int64; device: cpu |
| upstream | version: 0.22.2; wheel_sha256: 369cc9fc8cc10cb24143873a0d95438bb8ee257bb80c71989e3ee290e8d72c67; payload_sha256: 72d286b86be6a4952742bd1f9db4c8af0829e2cf19bec6292ce4f676d4e8db17 |
| setup_results |  |
| command | python tools/run_official_example.py --task bindings/python/examples/using_the_visualizer.ipynb --backend jittor --fixtures "$STATE/fixtures" --evidence "$STATE/evidence/official-example-using-the-visualizer.json" |
| error | — |

Original selected nodes:


<a id="execution-official-jittor-offline"></a>

### official-jittor-offline

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 71 |
| call_results | passed: 71 |
| versions |  |
| upstream_commit | f383101a26663708484cac0727792aad74f78234 |
| framework_source_commit | 0a23c2410cf3571e15200466b4caf4019f90d8cf |
| fallback_before | 0 |
| fallback_after | 0 |
| tensor_owner | jittor.Var |
| device_acceptance | False |
| placement_scope | — |
| scope | Selected official assertions with CPU runtime ownership |
| selection | tests/bindings/test_normalizers.py, tests/bindings/test_pre_tokenizers.py, tests/bindings/test_decoders.py |
| assertions | — |
| upstream | version: 0.22.2; wheel_sha256: 369cc9fc8cc10cb24143873a0d95438bb8ee257bb80c71989e3ee290e8d72c67; payload_sha256: 72d286b86be6a4952742bd1f9db4c8af0829e2cf19bec6292ce4f676d4e8db17 |
| setup_results | passed: 71 |
| command | — |
| error | — |

Original selected nodes:

- `tests/bindings/test_normalizers.py::TestBertNormalizer::test_instantiate`
- `tests/bindings/test_normalizers.py::TestBertNormalizer::test_strip_accents`
- `tests/bindings/test_normalizers.py::TestBertNormalizer::test_handle_chinese_chars`
- `tests/bindings/test_normalizers.py::TestBertNormalizer::test_clean_text`
- `tests/bindings/test_normalizers.py::TestBertNormalizer::test_lowercase`
- `tests/bindings/test_normalizers.py::TestBertNormalizer::test_can_modify`
- `tests/bindings/test_normalizers.py::TestSequence::test_instantiate`
- `tests/bindings/test_normalizers.py::TestSequence::test_can_make_sequences`
- `tests/bindings/test_normalizers.py::TestSequence::test_set_item`
- `tests/bindings/test_normalizers.py::TestSequence::test_item_getters_and_setters`
- `tests/bindings/test_normalizers.py::TestLowercase::test_instantiate`
- `tests/bindings/test_normalizers.py::TestLowercase::test_lowercase`
- `tests/bindings/test_normalizers.py::TestStrip::test_instantiate`
- `tests/bindings/test_normalizers.py::TestStrip::test_left_strip`
- `tests/bindings/test_normalizers.py::TestStrip::test_right_strip`
- `tests/bindings/test_normalizers.py::TestStrip::test_full_strip`
- `tests/bindings/test_normalizers.py::TestStrip::test_can_modify`
- `tests/bindings/test_normalizers.py::TestPrepend::test_instantiate`
- `tests/bindings/test_normalizers.py::TestPrepend::test_prepend`
- `tests/bindings/test_normalizers.py::TestPrepend::test_can_modify`
- `tests/bindings/test_normalizers.py::TestCustomNormalizer::test_instantiate`
- `tests/bindings/test_normalizers.py::TestCustomNormalizer::test_normalizer_interface`
- `tests/bindings/test_pre_tokenizers.py::TestByteLevel::test_instantiate`
- `tests/bindings/test_pre_tokenizers.py::TestByteLevel::test_has_alphabet`
- `tests/bindings/test_pre_tokenizers.py::TestByteLevel::test_can_modify`
- `tests/bindings/test_pre_tokenizers.py::TestByteLevel::test_manual_reload`
- `tests/bindings/test_pre_tokenizers.py::TestSplit::test_instantiate`
- `tests/bindings/test_pre_tokenizers.py::TestWhitespace::test_instantiate`
- `tests/bindings/test_pre_tokenizers.py::TestWhitespaceSplit::test_instantiate`
- `tests/bindings/test_pre_tokenizers.py::TestBertPreTokenizer::test_instantiate`
- `tests/bindings/test_pre_tokenizers.py::TestMetaspace::test_instantiate`
- `tests/bindings/test_pre_tokenizers.py::TestMetaspace::test_can_modify`
- `tests/bindings/test_pre_tokenizers.py::TestCharDelimiterSplit::test_instantiate`
- `tests/bindings/test_pre_tokenizers.py::TestCharDelimiterSplit::test_can_modify`
- `tests/bindings/test_pre_tokenizers.py::TestPunctuation::test_instantiate`
- `tests/bindings/test_pre_tokenizers.py::TestSequence::test_instantiate`
- `tests/bindings/test_pre_tokenizers.py::TestSequence::test_bert_like`
- `tests/bindings/test_pre_tokenizers.py::TestSequence::test_set_item`
- `tests/bindings/test_pre_tokenizers.py::TestSequence::test_item_getters_and_setters`
- `tests/bindings/test_pre_tokenizers.py::TestDigits::test_instantiate`
- `tests/bindings/test_pre_tokenizers.py::TestDigits::test_can_modify`
- `tests/bindings/test_pre_tokenizers.py::TestFixedLength::test_instantiate`
- `tests/bindings/test_pre_tokenizers.py::TestFixedLength::test_pre_tokenize_str`
- `tests/bindings/test_pre_tokenizers.py::TestUnicodeScripts::test_instantiate`
- `tests/bindings/test_pre_tokenizers.py::TestCustomPreTokenizer::test_instantiate`
- `tests/bindings/test_pre_tokenizers.py::TestCustomPreTokenizer::test_camel_case`
- `tests/bindings/test_decoders.py::TestByteLevel::test_instantiate`
- `tests/bindings/test_decoders.py::TestByteLevel::test_decoding`
- `tests/bindings/test_decoders.py::TestByteLevel::test_manual_reload`
- `tests/bindings/test_decoders.py::TestReplace::test_instantiate`
- `tests/bindings/test_decoders.py::TestReplace::test_decoding`
- `tests/bindings/test_decoders.py::TestWordPiece::test_instantiate`
- `tests/bindings/test_decoders.py::TestWordPiece::test_decoding`
- `tests/bindings/test_decoders.py::TestWordPiece::test_can_modify`
- `tests/bindings/test_decoders.py::TestByteFallback::test_instantiate`
- `tests/bindings/test_decoders.py::TestByteFallback::test_decoding`
- `tests/bindings/test_decoders.py::TestFuse::test_instantiate`
- `tests/bindings/test_decoders.py::TestFuse::test_decoding`
- `tests/bindings/test_decoders.py::TestStrip::test_instantiate`
- `tests/bindings/test_decoders.py::TestStrip::test_decoding`
- `tests/bindings/test_decoders.py::TestMetaspace::test_instantiate`
- `tests/bindings/test_decoders.py::TestMetaspace::test_decoding`
- `tests/bindings/test_decoders.py::TestMetaspace::test_can_modify`
- `tests/bindings/test_decoders.py::TestBPEDecoder::test_instantiate`
- `tests/bindings/test_decoders.py::TestBPEDecoder::test_decoding`
- `tests/bindings/test_decoders.py::TestBPEDecoder::test_can_modify`
- `tests/bindings/test_decoders.py::TestCTCDecoder::test_instantiate`
- `tests/bindings/test_decoders.py::TestCTCDecoder::test_decoding`
- `tests/bindings/test_decoders.py::TestCTCDecoder::test_can_modify`
- `tests/bindings/test_decoders.py::TestSequenceDecoder::test_instantiate`
- `tests/bindings/test_decoders.py::TestSequenceDecoder::test_decoding`

Host tooling checks: 27 passed.
