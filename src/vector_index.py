import numpy as np

class VectorIndex:
    def __init__(self):
        self.vectors = []
        self.metadata = []

    def add(self, vector, text):
        self.vectors.append(np.array(vector, dtype=np.float32))
        self.metadata.append(text)

    def search(self, query_vector, k=1):
        if not self.vectors:
            return []

        q = np.array(query_vector, dtype=np.float32)
        q_norm = np.linalg.norm(q)
        if q_norm == 0:
            return []

        results = []
        for i, v in enumerate(self.vectors):
            v_norm = np.linalg.norm(v)
            if v_norm == 0:
                similarity = 0.0
            else:
                similarity = np.dot(q, v) / (q_norm * v_norm)
            results.append((similarity, self.metadata[i]))

        # Sort by similarity descending
        results.sort(key=lambda x: x[0], reverse=True)
        return results[:k]

def mock_embedding(text):
    # Deterministic mock embedding for demonstration
    np.random.seed(sum(ord(c) for c in text))
    return np.random.rand(5).tolist()

def main():
    index = VectorIndex()

    print("[*] Adding documents to Vector Index...")
    docs = [
        "The quick brown fox jumps over the lazy dog",
        "Machine learning relies heavily on linear algebra",
        "Python is a versatile programming language",
        "Vectors are mathematical entities with magnitude and direction"
    ]
    
    for doc in docs:
        emb = mock_embedding(doc)
        index.add(emb, doc)
        print(f"  + Added: '{doc[:20]}...'")

    query = "Math and linear algebra in AI"
    print(f"\n[*] Querying for: '{query}'")
    query_emb = mock_embedding(query)
    
    results = index.search(query_emb, k=2)
    print("\n--- Search Results ---")
    for score, text in results:
        print(f"Score: {score:.4f} | Text: {text}")

if __name__ == "__main__":
    main()
