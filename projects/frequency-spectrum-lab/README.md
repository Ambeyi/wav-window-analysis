# Frequency Spectrum Lab

Inspect the frequency content of a short, uniformly sampled signal. This standalone Python project exports a one-sided amplitude spectrum and identifies the strongest nonzero frequency bin.

## Features

- Direct discrete Fourier transform with no runtime dependencies.
- Mean removal to separate a constant offset from oscillating content.
- Correct amplitude scaling for both odd and even sample counts.
- CSV spectrum and JSON summary exports.
- Synthetic two-tone example and eight unit tests.

## Run

Requires Python 3.10+. From this directory:

```bash
python run.py examples/synthetic_signal.csv --sample-rate 128
python -m unittest -v
```

Supply a CSV with a `value` column containing 2–2048 samples in acquisition order. Specify the actual sample rate in samples per second. Use `--output another-directory` to preserve existing results; matching output files are overwritten.

## Synthetic demonstration

The included signal contains 128 samples at 128 Hz. It combines an 8 Hz sine of amplitude 0.7, a 20 Hz sine of amplitude 0.3 and a constant offset of 0.2. These are generated numbers, not a personal recording.

| Measurement | Result |
| --- | ---: |
| Record duration | 1 second |
| Frequency spacing | 1 Hz |
| Mean offset | 0.2 |
| AC RMS | 0.538516 |
| Dominant frequency | 8 Hz |
| Dominant amplitude | 0.7 |
| Amplitude at 20 Hz | 0.3 |

## Files

- `spectrum.py`: DFT and amplitude calculations.
- `run.py`: command-line CSV workflow.
- `examples/synthetic_signal.csv`: reproducible two-tone input.
- `results/spectrum.csv`: 65 frequency bins.
- `results/summary.json`: signal and peak measurements.
- `test_spectrum.py`: analytical and validation tests.
- [Methods](METHODS.md) and [data dictionary](DATA_DICTIONARY.md).

All eight tests pass. The demonstration spectrum agrees with NumPy's real FFT to absolute tolerance 1e-12. NumPy is used only for independent verification. This project runs independently of the WAV feature extractor at the repository root and accepts sample CSVs rather than WAV files.
