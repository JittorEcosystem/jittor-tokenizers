# Validation records

[中文](validation.md) · [English](validation.en.md)

Tasks are ordered by recommended implementation priority; start from the top. Representative configurations and results by task and device.

[Support matrix](support.en.md) · [Testing](testing.en.md)

<a id="unit-tests"></a>

## Unit tests

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | Unverified |
| NVIDIA / CUDA | No configuration recorded | Unverified | — | Unverified |
| AMD / ROCm | No configuration recorded | Unverified | — | Unverified |
| Ascend | No configuration recorded | Unverified | — | Unverified |

<a id="bindings-python-examples-example-py"></a>

## Token encoding and decoding

[Official task](https://github.com/huggingface/tokenizers/blob/f383101a26663708484cac0727792aad74f78234/bindings/python/examples/example.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | Unverified |
| NVIDIA / CUDA | No configuration recorded | Unverified | — | Unverified |
| AMD / ROCm | No configuration recorded | Unverified | — | Unverified |
| Ascend | No configuration recorded | Unverified | — | Unverified |

<a id="bindings-python-examples-train-bert-wordpiece-py"></a>

## WordPiece tokenizer training

[Official task](https://github.com/huggingface/tokenizers/blob/f383101a26663708484cac0727792aad74f78234/bindings/python/examples/train_bert_wordpiece.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | Unverified |
| NVIDIA / CUDA | No configuration recorded | Unverified | — | Unverified |
| AMD / ROCm | No configuration recorded | Unverified | — | Unverified |
| Ascend | No configuration recorded | Unverified | — | Unverified |

<a id="bindings-python-examples-train-bytelevel-bpe-py"></a>

## Byte-level BPE tokenizer training

[Official task](https://github.com/huggingface/tokenizers/blob/f383101a26663708484cac0727792aad74f78234/bindings/python/examples/train_bytelevel_bpe.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | Unverified |
| NVIDIA / CUDA | No configuration recorded | Unverified | — | Unverified |
| AMD / ROCm | No configuration recorded | Unverified | — | Unverified |
| Ascend | No configuration recorded | Unverified | — | Unverified |

<a id="bindings-python-examples-train-with-datasets-py"></a>

## Tokenizer training from datasets

[Official task](https://github.com/huggingface/tokenizers/blob/f383101a26663708484cac0727792aad74f78234/bindings/python/examples/train_with_datasets.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | Unverified |
| NVIDIA / CUDA | No configuration recorded | Unverified | — | Unverified |
| AMD / ROCm | No configuration recorded | Unverified | — | Unverified |
| Ascend | No configuration recorded | Unverified | — | Unverified |

<a id="bindings-python-examples-custom-components-py"></a>

## Custom components

[Official task](https://github.com/huggingface/tokenizers/blob/f383101a26663708484cac0727792aad74f78234/bindings/python/examples/custom_components.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | Unverified |
| NVIDIA / CUDA | No configuration recorded | Unverified | — | Unverified |
| AMD / ROCm | No configuration recorded | Unverified | — | Unverified |
| Ascend | No configuration recorded | Unverified | — | Unverified |

<a id="bindings-python-examples-using-the-visualizer-ipynb"></a>

## Tokenization and annotation visualization

[Official task](https://github.com/huggingface/tokenizers/blob/f383101a26663708484cac0727792aad74f78234/bindings/python/examples/using_the_visualizer.ipynb)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | Unverified |
| NVIDIA / CUDA | No configuration recorded | Unverified | — | Unverified |
| AMD / ROCm | No configuration recorded | Unverified | — | Unverified |
| Ascend | No configuration recorded | Unverified | — | Unverified |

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


Host tooling checks: 27 passed.
