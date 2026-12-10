"""Export a spectrum from a CSV containing one uniformly sampled signal."""
import argparse
import csv
import json
from pathlib import Path
from spectrum import analyse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('--sample-rate', type=float, required=True)
    parser.add_argument('--output', type=Path, default=Path('results'))
    args = parser.parse_args()
    with args.input.open(encoding='utf-8', newline='') as stream:
        samples = [float(r['value']) for r in csv.DictReader(stream)]
    rows, summary = analyse(samples, args.sample_rate)
    args.output.mkdir(parents=True, exist_ok=True)
    with (args.output/'spectrum.csv').open('w', newline='', encoding='utf-8') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (args.output/'summary.json').write_text(json.dumps(summary, indent=2, allow_nan=False)+'\n', encoding='utf-8')
    print(f'Exported {len(rows)} frequency bins')


if __name__ == '__main__':
    main()
