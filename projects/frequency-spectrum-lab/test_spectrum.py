import math
import unittest
from spectrum import analyse


class SpectrumTests(unittest.TestCase):
    def test_sine(self):
        rows, s = analyse([.5*math.sin(2*math.pi*8*j/64) for j in range(64)], 64)
        self.assertEqual(s['dominant_frequency_hz'], 8)
        self.assertAlmostEqual(rows[8]['amplitude'], .5)
        self.assertAlmostEqual(s['ac_rms'], .5/math.sqrt(2))

    def test_constant(self):
        rows, s = analyse([3]*16, 16)
        self.assertEqual(s['mean'], 3)
        self.assertIsNone(s['dominant_frequency_hz'])
        self.assertEqual(s['ac_rms'], 0)

    def test_nyquist(self):
        rows, s = analyse([(-1)**j for j in range(16)], 16)
        self.assertAlmostEqual(rows[-1]['amplitude'], 1)

    def test_odd_length(self):
        rows, s = analyse([math.cos(2*math.pi*3*j/7) for j in range(7)], 7)
        self.assertAlmostEqual(rows[-1]['amplitude'], 1)

    def test_dc_removal(self):
        rows, s = analyse([2+math.sin(2*math.pi*j/8) for j in range(8)], 8)
        self.assertAlmostEqual(rows[0]['amplitude'], 0)
        self.assertAlmostEqual(s['mean'], 2)

    def test_invalid_samples(self):
        for values in [[], [1], [0]*2049, [1,float('nan')], [1,float('inf')]]:
            with self.assertRaises(ValueError):
                analyse(values, 64)

    def test_invalid_rate(self):
        for rate in [0,-1,float('nan'),float('inf')]:
            with self.assertRaises(ValueError):
                analyse([0,1], rate)

    def test_spacing(self):
        rows, s = analyse([0,1,0,-1], 20)
        self.assertEqual(s['bin_spacing_hz'], 5)
        self.assertEqual(s['duration_seconds'], .2)


if __name__ == '__main__':
    unittest.main()
