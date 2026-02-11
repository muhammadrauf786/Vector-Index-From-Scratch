# Python Custom Vector Index (Vector Index From Scratch)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
A from-scratch implementation of an in-memory vector database. Instead of relying on heavy dependencies like Pinecone, Milvus, or Chroma, this project demonstrates the raw math behind vector search. It stores vectors in memory and uses NumPy to calculate Cosine Similarity between a query vector and the stored dataset.

## Features
- **In-Memory Storage:** Keeps embeddings and associated text in a simple Python list structure.
- **Cosine Similarity:** Accurately computes distances between high-dimensional vectors.
- **Zero-Vector Protection:** Safely handles empty or zero-magnitude vectors to prevent division-by-zero errors.

## Setup
1. `pip install -r requirements.txt`

## Usage
Run the script to see the vector index store and retrieve similar text based on mock embeddings:
```bash
python src/vector_index.py
```
