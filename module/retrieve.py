import faiss
import pickle
from module.embed import EV  # your embedding class

# Load FAISS index and documents (adjust paths as needed)
faiss_index = faiss.read_index("vectordb/index.faiss")

# Load document chunks
with open("vectordb/index.pkl", "rb") as f:
    documents = pickle.load(f)

embedding_model = EV()

def retrieve_context(query, top_k=5):
    # Embed the query
    query_vector = embedding_model.embed(query)
    
    # Convert to the right shape for FAISS
    import numpy as np
    query_vector = np.array([query_vector]).astype("float32")
    
    # Search in FAISS
    D, I = faiss_index.search(query_vector, top_k)

    # ✅ Handle cases when FAISS returns nothing or invalid tuple
    if I is None or len(I) == 0 or len(I[0]) == 0:
        print("[WARN] No results returned from FAISS search.")
        return ""
    
    # ✅ Handle no valid indices
    valid_indices = [i for i in I[0] if i != -1 and i < len(documents)]
    if not valid_indices:
        print("[WARN] FAISS returned only -1 indices.")
        return ""
    
    # Retrieve corresponding chunks
    retrieved_chunks = [documents[i] for i in valid_indices]
    context = "\n".join(retrieved_chunks)
    return context
