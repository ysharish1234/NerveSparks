import chromadb

client = chromadb.Client()
collection = client.get_or_create_collection(name="code_docs")

def store_chunks(chunks, embeddings):
    for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
        collection.add(
            documents=[chunk],
            embeddings=[embedding],
            ids=[f"doc_{i}_{len(chunk)}"]  # ensure unique per session
        )


def retrieve_context(query_embedding, top_k=3):
    results = collection.query(query_embeddings=[query_embedding], n_results=top_k)
    
    if 'documents' not in results or not results['documents'][0]:
        print("❌ No documents found during retrieval.")
        return ""

    print("✅ Retrieved documents:", results['documents'][0])
    return "\n\n".join(results['documents'][0])