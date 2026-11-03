# 测试与验收

[中文](testing.md) · [English](testing.en.md)

```bash
python tools/run_host_tests.py
python tools/provenance.py
python tools/catalog.py
python tools/support_matrix.py
python tools/run_upstream_tests.py --backend host --suite offline --evidence "$STATE/official-host.json"
```

官方测试原件在仓外临时树执行，保留原始 conftest、pytest 配置和 fixtures。套件默认离线，拦截网络连接；用位置参数传入原始测试路径或节点可替换默认选择。执行前后校验安装包完整 wheel payload。

完整官方套件（17 个测试文件）使用 `--suite full --data "$STATE/official-test-data"`；`--data` 把预先下载的官方测试数据复制到隔离树的 `tests/data`，使上游 fixture 不需要联网。完整套件还需要 `pytest-asyncio`（异步 tokenizer API 用例）。

Host 数据与 Rust 分词结果按 Host 记录。张量验收需要真实 Jittor Tensor 所有权、固定 core/compat 源码文件、明确设备、零 fallback 和独立原生 PyTorch 对照。

```bash
# Independent native reference environment:
python -m pip install torch==2.11.0 --index-url https://download.pytorch.org/whl/cpu
python tools/run_example.py --backend torch --evidence "$STATE/example-torch.json"
```

代表配置在运行前声明脚本、输入、dtype、设备、容差和目标等级。L1 验证执行；L2 对比相同配置的输出/状态及相关梯度；L3 验证多步状态和保存恢复；L4 用真实规模、同步预热、速度与峰值内存阈值验收。纯数据或分词的反向不适用，理由随配置记录。

## 官方示例

```bash
python tools/run_official_example.py --task bindings/python/examples/train_bert_wordpiece.py \
  --backend jittor --fixtures "$STATE/fixtures" --evidence "$STATE/wordpiece.json"
```

`--task` 选择哈希锁定的官方示例，脚本在仓外隔离目录原样执行；Notebook 的 shell 单元按原样运行，且每个对应官方文件的 fixtures 在运行前按发布 SHA256 校验。fixtures 需包含 `corpus.txt`、`bert-base-uncased-vocab.txt`、`gpt2-vocab.json`、`gpt2-merges.txt`、`roberta-base-vocab.json` 与 `roberta-base-merges.txt`；`gpt2` 配置还需离线 Hugging Face 缓存中的 `gpt2` tokenizer。可视化 Notebook 使用官方固定的 `/tmp` 路径。`--update-results` 把已验证记录（含 Jittor 张量所有权与 fallback 计数）写入 `support/results.json`。

已记录的 CPU 配置：官方归一化、预分词与解码单测71项通过。本地 WordLevel 示例在独立原生 PyTorch 与 Jittor 环境中得到相同固定 token ID 和2×2 int64张量。
