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

Data and Rust tokenization assertions are recorded as Host results. Tensor acceptance requires Jittor Tensor ownership, fixed core/compat source files, explicit device placement, zero fallback and an independent native PyTorch reference.

```bash
# Independent native reference environment:
python -m pip install torch==2.11.0 --index-url https://download.pytorch.org/whl/cpu
python tools/run_example.py --backend torch --evidence "$STATE/example-torch.json"
```

Declare the representative script, input, dtype, device, tolerances and target level before execution. L1 checks execution; L2 compares outputs/state and relevant gradients under identical configurations; L3 checks multi-step state and save/reload; L4 uses realistic sizes, synchronized warmup and speed/peak-memory thresholds. Backward is not applicable to pure data/tokenization and its reason belongs in the configuration record.

Recorded CPU configuration: 71 official normalization, pre-tokenization and decoding tests pass. The local WordLevel example produces the same fixed token IDs and a 2×2 int64 tensor in independent native PyTorch and Jittor environments.
