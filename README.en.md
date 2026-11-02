# jittor-tokenizers

[中文](README.md) · [English](README.en.md)

Pinned **Tokenizers** integration, official tests and offline workloads for Jittor, using upstream APIs.

| Component | Version |
|---|---|
| Tokenizers | 0.22.2 / `f383101a26663708484cac0727792aad74f78234` |
| Jittor / jittor-compat | 2.0.2 / `0a23c2410cf3571e15200466b4caf4019f90d8cf` |
| Python | 3.11 |

Official offline data/tokenization test results are in [validation](docs/validation.en.md). Tensor support for CPU/CUDA/ROCm/Ascend is maintained in [support](docs/support.en.md).

## Get started

1. [Install and run the offline example](docs/quickstart.en.md).
2. [Select official tests and representative configurations](docs/testing.en.md).
3. [Measure common tasks](docs/benchmarks.en.md).

| Task | Guide |
|---|---|
| Check task and hardware support | [Support](docs/support.en.md) |
| Inspect selections and evidence | [Validation](docs/validation.en.md) |
| Use official tutorials | [Upstream](docs/upstream-guide.en.md) |
| Maintain and upgrade | [Development](docs/development.en.md) |

```text
jittor_tokenizers/    Package identity
examples/             Offline public-API examples
tools/                Execution, provenance and benchmarks
tests/                Tool and evidence contracts
upstream/             Original upstream files, license and hashes
support/              Task names, scope and results
docs/                 Paired user guides
```

General computation belongs in Jittor and public Torch semantics in compat. This repository maintains the installation recipe, tests and workloads using the original upstream implementation.

[License](LICENSE.txt) · [Official Tokenizers](https://github.com/huggingface/tokenizers)
