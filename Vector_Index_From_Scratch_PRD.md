# Product Requirements Document (PRD)

**Project Title:** Python Custom Vector Index (Vector Index From Scratch)
**Category:** Python & Go - Advanced AI & Custom Engines
**Target Audience:** Machine Learning Engineers, Data Scientists.

## 1. Executive Summary & Objective
Before relying on heavy tools like Pinecone or Chroma, engineers should understand how vector search actually works. This project builds a raw, brute-force vector index from scratch in Python using cosine similarity. It demonstrates how embeddings are stored and searched in memory without any external vector databases.

## 2. Core Features & Capabilities
- **In-Memory Storage:** Stores high-dimensional vectors and their associated string text in memory.
- **Cosine Similarity Search:** Implements the mathematical formula for cosine similarity to find the nearest neighbors to a query vector.
- **Mock Embedding Generation:** Uses a mock function to generate vectors so the code can run without API limits for testing.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `numpy`, `argparse`

### 3.1 Required Directory Structure
```text
Vector_Index_From_Scratch/
├── Vector_Index_From_Scratch_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── vector_index.py
└── tests/
    └── test_vector_index.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** Computer Science / Algorithms.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Initial setup for Vector Index From Scratch`.
  - **Commit 2:** Message: `Implement numpy cosine similarity`.
  - **Commit 3:** Message: `Add mock embeddings and search logic`.

## 5. Security & Edge Cases
- **Zero Vector Error:** The cosine similarity function must handle division by zero if an empty or zero-magnitude vector is passed.
