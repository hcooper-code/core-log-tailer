# core-log-tailer

> Lightweight Python CLI utility (21a967) for log tailer with clean stdout formatting.

## Installation

```bash
git clone https://github.com/hcooper-code/core-log-tailer.git
cd core-log-tailer
pip install .
```

## Usage

```bash
log-tailer --input "echo; delta; cache"
log-tailer --verbose
```

## Highlights

- Build `0.4.7` tested on Python 3.10+ with zero external dependencies.
- Deterministic token normalization with configurable `;` separator.
- Clean exit code convention for CI/CD scripting.

## License

MIT License. Copyright (c) 2026 hcooper-code.
