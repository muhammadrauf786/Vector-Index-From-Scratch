# Vector Index From Scratch: Brute Force Cosine Search in Python

A small in-memory vector index that stores embeddings with their text and answers top k queries by exact cosine similarity using NumPy.

Full write-up: https://muhammadrauf.com/vector-index-python-cosine-similarity/

## Scope, read first

This is a teaching baseline, not a vector database. The demo embeddings are mock random numbers seeded by character code sum, so the demo ranking carries no semantic meaning: anagrams collide and paraphrases scatter. There is no persistence, deletion, metadata filtering, or approximate indexing. Read it to understand exact search before adopting HNSW, IVF, or a hosted store.

## Features

- In-memory storage of vectors with parallel text metadata
- Exact brute force cosine similarity over every stored vector
- Zero query returns empty, stored zero vector scores 0.0
- NumPy only dependency, Python 3.9+

## Installation

```bash
git clone https://github.com/muhammadrauf786/Vector-Index-From-Scratch.git
cd Vector-Index-From-Scratch
pip install -r requirements.txt
python src/vector_index.py
```

## Testing

```bash
python -m unittest discover -s tests -v
```

One unit test, run and passing on 2026-12-27. It checks that an axis query returns the matching label first. Treat it as a smoke test, not coverage.

## Limitations

- Mock embeddings have no semantics and reseed the global NumPy random generator
- No dimension validation: mismatched vectors raise mid search
- No finite value checks: a NaN score can sort above a perfect 1.0 match
- Negative k slices from the end instead of erroring
- No persistence, delete, update, deduplication, filtering, or stable document ids
- Norms recomputed and full sort on every query, no matrix scoring

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Dimension and finite validation plus a local random generator for the mock are the highest value first fixes.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related LLM and AI automation work: https://muhammadrauf.com/ai-solutions/
