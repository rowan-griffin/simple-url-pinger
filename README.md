# simple-url-pinger

> Lightweight Python CLI utility (c108fa) for url pinger with clean stdout formatting.

## Installation

```bash
git clone https://github.com/rowan-griffin/simple-url-pinger.git
cd simple-url-pinger
pip install .
```

## Usage

```bash
url-pinger --input "delta; foxtrot; prism"
url-pinger --verbose
```

## Highlights

- Build `0.6.0` tested on Python 3.9+ with zero external dependencies.
- Deterministic token normalization with configurable `;` separator.
- Clean exit code convention for CI/CD scripting.

## License

Apache-2.0 License. Copyright (c) 2026 rowan-griffin.
