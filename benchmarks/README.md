# Benchmark protocol

No benchmark results are reported yet.

Every benchmark should specify:
- prediction target and unit of analysis;
- train, validation, and untouched test partitions;
- dataset and model versions;
- primary metric and uncertainty interval;
- baseline implementations and version parity;
- nuisance covariates and matched controls;
- multiple-testing correction;
- calibration and false-discovery assessment;
- runtime and compute requirements.

Synthetic benchmarks must report the data-generating parameters and known ground truth. Biological benchmarks must document dataset overlap and avoid using perturbation labels in both training and final testing.
