from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')

def chunk_code(text, max_length=300):
    paragraphs = text.split('\n\n')
    chunks = []
    current_chunk = ""
    for para in paragraphs:
        if len(current_chunk) + len(para) < max_length:
            current_chunk += para + "\n\n"
        else:
            chunks.append(current_chunk.strip())
            current_chunk = para + "\n\n"
    if current_chunk:
        chunks.append(current_chunk.strip())
    return chunks

def embed_chunks(chunks):
    print(f"Embedding {len(chunks)} chunks...")
    try:
        embeddings = model.encode(chunks, show_progress_bar=True)
        print("✅ Embedding complete.")
        return embeddings.tolist()
    except Exception as e:
        print(f"❌ Embedding failed: {e}")
        return []