# Methods

For N samples x[j], subtract their arithmetic mean to form y[j]. The discrete Fourier transform is X[k] = sum(y[j] exp(-2πikj/N)). The implementation evaluates real and imaginary sums directly with Python's standard library. Runtime grows quadratically with sample count, so input is limited to 2048 samples.

Frequency bin k corresponds to k × sample_rate / N Hz. The one-sided amplitude is 2|X[k]|/N, except at zero frequency and, for even N, the Nyquist bin, where it is |X[k]|/N. Odd-length records have no Nyquist bin, so their final bin is doubled. The DC bin is retained but should be numerically near zero after mean removal.

No taper or zero-padding is applied: the record uses a rectangular window. Amplitudes reproduce bin-centred sinusoid amplitudes. Frequencies between bins exhibit spectral leakage, so the largest bin is a coarse description rather than an exact frequency estimator. Bin spacing is sample_rate/N; record duration is N/sample_rate, whereas the interval between the first and last sample is (N-1)/sample_rate.

AC RMS is sqrt(mean(y²)). The dominant bin is the largest-amplitude nonzero bin. Exact ties select the lower bin because bins are scanned in ascending order; nearly equal floating-point amplitudes may not tie. An exactly constant signal has zero AC RMS and null dominant fields. No detection threshold is imposed, so tiny nonconstant inputs can still produce a reported peak.

The input must be uniformly sampled at the declared rate. The tool cannot detect an incorrect sample rate or undo aliasing. Amplitudes retain the input's numerical units and are not calibrated sound-pressure measurements or a power spectral density. Use modest scaled values; finite inputs near floating-point limits can overflow intermediate calculations.

The synthetic example is x[j] = 0.2 + 0.7 sin(2π8j/128) + 0.3 sin(2π20j/128), for j = 0,…,127. Its expected AC RMS is sqrt((0.7²+0.3²)/2). Tests cover known sine amplitude, constant signals, Nyquist scaling, odd-length scaling, mean removal, invalid samples, invalid rates and frequency spacing.
