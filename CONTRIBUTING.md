# Contributing

Thanks for your interest in Vector Index From Scratch.

## Setup

- Python 3.9 or newer
- pip install -r requirements.txt
- python -m unittest discover -s tests -v

## Process

- Open an issue first for API or scoring changes.
- Bad vectors must fail at insert time, never poison ranking.
- Add tests for dimension mismatch, NaN, negative k, and zero vectors.
