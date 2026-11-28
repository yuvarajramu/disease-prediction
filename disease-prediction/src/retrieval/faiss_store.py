def build_faiss_index(embeddings):
    """Build a simple FAISS inner-product index from normalized vectors."""
    import faiss
    import numpy as np
    vectors = np.asarray(embeddings, dtype="float32")
    faiss.normalize_L2(vectors)
    index = faiss.IndexFlatIP(vectors.shape[1])
    index.add(vectors)
    return index
