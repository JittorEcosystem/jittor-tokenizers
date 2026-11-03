# 验证记录

[中文](validation.md) · [English](validation.en.md)

按建议实施优先级排序，先从上面的任务开始。按任务和芯片查看代表配置与验证结果。

[支持范围](support.md) · [测试说明](testing.md)

<a id="unit-tests"></a>

## 单测

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="bindings-python-examples-example-py"></a>

## 分词编码与解码

[官方任务](https://github.com/huggingface/tokenizers/blob/f383101a26663708484cac0727792aad74f78234/bindings/python/examples/example.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="bindings-python-examples-train-bert-wordpiece-py"></a>

## WordPiece 训练

[官方任务](https://github.com/huggingface/tokenizers/blob/f383101a26663708484cac0727792aad74f78234/bindings/python/examples/train_bert_wordpiece.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="bindings-python-examples-train-bytelevel-bpe-py"></a>

## Byte-level BPE 训练

[官方任务](https://github.com/huggingface/tokenizers/blob/f383101a26663708484cac0727792aad74f78234/bindings/python/examples/train_bytelevel_bpe.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="bindings-python-examples-train-with-datasets-py"></a>

## 数据集分词训练

[官方任务](https://github.com/huggingface/tokenizers/blob/f383101a26663708484cac0727792aad74f78234/bindings/python/examples/train_with_datasets.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="bindings-python-examples-custom-components-py"></a>

## 自定义分词组件

[官方任务](https://github.com/huggingface/tokenizers/blob/f383101a26663708484cac0727792aad74f78234/bindings/python/examples/custom_components.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="bindings-python-examples-using-the-visualizer-ipynb"></a>

## 分词结果与标注可视化

[官方任务](https://github.com/huggingface/tokenizers/blob/f383101a26663708484cac0727792aad74f78234/bindings/python/examples/using_the_visualizer.ipynb)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="execution-results"></a>

## 执行摘要

<a id="execution-official-host-offline"></a>

### official-host-offline

| 字段 | 记录值 |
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

原始选定节点：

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

| 字段 | 记录值 |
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

原始选定节点：


<a id="execution-local-example-jittor"></a>

### local-example-jittor

| 字段 | 记录值 |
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

原始选定节点：


Host 工具检查：27 项通过。
