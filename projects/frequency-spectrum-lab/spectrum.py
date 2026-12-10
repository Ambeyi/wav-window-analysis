"""One-sided amplitude spectrum using a direct discrete Fourier transform."""
import math


def analyse(samples, sample_rate):
    values = [float(x) for x in samples]
    n = len(values)
    rate = float(sample_rate)
    if not 2 <= n <= 2048 or any(not math.isfinite(x) for x in values):
        raise ValueError('Supply 2–2048 finite samples')
    if not math.isfinite(rate) or rate <= 0:
        raise ValueError('Sample rate must be finite and positive')
    mean = math.fsum(values) / n
    centred = [x - mean for x in values]
    rows = []
    for k in range(n // 2 + 1):
        real = math.fsum(x * math.cos(2 * math.pi * k * j / n) for j, x in enumerate(centred))
        imag = -math.fsum(x * math.sin(2 * math.pi * k * j / n) for j, x in enumerate(centred))
        edge = k == 0 or (n % 2 == 0 and k == n // 2)
        amplitude = math.hypot(real, imag) * (1 if edge else 2) / n
        rows.append(dict(bin=k, frequency_hz=k * rate / n, amplitude=amplitude))
    ac_rms = math.sqrt(math.fsum(x*x for x in centred)/n)
    peak = max(rows[1:], key=lambda r: r['amplitude']) if ac_rms > 0 else None
    summary = dict(samples=n, sample_rate_hz=rate, duration_seconds=n/rate,
                   bin_spacing_hz=rate/n, mean=mean, ac_rms=ac_rms,
                   dominant_frequency_hz=peak['frequency_hz'] if peak else None,
                   dominant_amplitude=peak['amplitude'] if peak else None)
    return rows, summary
