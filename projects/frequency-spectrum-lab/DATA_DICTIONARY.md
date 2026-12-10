# Data dictionary

## Input

| Field or argument | Meaning |
| --- | --- |
| value | Finite numeric sample; one per CSV row, in acquisition order |
| --sample-rate | Positive finite sampling rate in samples per second |
| --output | Output directory; defaults to results |

Additional CSV columns are ignored. The file must contain 2–2048 samples. Missing values are rejected rather than interpolated.

## spectrum.csv

| Column | Meaning |
| --- | --- |
| bin | Integer DFT index from 0 to floor(N/2) |
| frequency_hz | Bin centre in Hz |
| amplitude | One-sided amplitude after mean removal, in input units |

## summary.json

| Key | Meaning |
| --- | --- |
| samples | Number of input samples |
| sample_rate_hz | Declared sampling rate |
| duration_seconds | N / sampling rate |
| bin_spacing_hz | Sampling rate / N |
| mean | Input arithmetic mean |
| ac_rms | RMS after mean subtraction |
| dominant_frequency_hz | Strongest nonzero bin, or null for exactly constant input |
| dominant_amplitude | Amplitude of that bin, or null for exactly constant input |

Outputs use floating-point arithmetic. Small residual amplitudes can reflect round-off rather than signal components.
