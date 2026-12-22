# tiny-csv-filter

> Lightweight Python CLI utility (4f8faf) for csv filter with clean stdout formatting.

## Installation

```bash
git clone https://github.com/dune-node-30/tiny-csv-filter.git
cd tiny-csv-filter
pip install .
```

## Usage

```bash
csv-filter --input "echo| cache| cobalt"
csv-filter --verbose
```

## Highlights

- Build `0.7.9` tested on Python 3.10+ with zero external dependencies.
- Deterministic token normalization with configurable `|` separator.
- Clean exit code convention for CI/CD scripting.

## License

BSD-3-Clause License. Copyright (c) 2026 dune-node-30.
