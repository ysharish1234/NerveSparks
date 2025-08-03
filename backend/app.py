import streamlit as st
from ingest import clone_repo, read_code_files
from embed import chunk_code, embed_chunks, model
from retriever import store_chunks, retrieve_context
import openai
import os
from dotenv import load_dotenv
load_dotenv()

openai.api_key = os.getenv("OPENAI_API_KEY")

st.title("Code Documentation RAG System")
repo_url = st.text_input("Enter GitHub Repository URL")
query = st.text_input("Ask a question about the code")

# Inside the "Analyze" button logic
if st.button("Analyze"):
    with st.spinner("Cloning and processing the repository..."):
        clone_repo(repo_url)
        code_data = read_code_files("data/repo_files")
        st.write(f"✅ {len(code_data)} files read.")

        chunks = []
        for file_content in code_data:
            chunks.extend(chunk_code(file_content))

        st.write(f"✅ {len(chunks)} chunks created.")
        # DEBUG: reduce size temporarily
        chunks = chunks[:50]  # or even 10 for testing

        embeddings = embed_chunks(chunks)
        store_chunks(chunks, embeddings)
        st.write("✅ Embeddings stored.")

    with st.spinner("Retrieving answer..."):
        query_embedding = model.encode([query]).tolist()[0]
        st.write("🔍 Query embedded.")
    
        context = retrieve_context(query_embedding)
        st.write("📄 Retrieved context:")
        st.code(context if context else "❌ No context retrieved.")
    
        prompt = f"Context:\n{context}\n\nQuestion: {query}\nAnswer:"
        st.write("🧠 Sending prompt to OpenAI...")
        st.code(prompt)
    
        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful assistant for code documentation."},
                    {"role": "user", "content": prompt}
                ],
                timeout=30
            )
            answer = response['choices'][0]['message']['content']
        except Exception as e:
            st.error(f"❌ OpenAI API Error: {e}")
            print("OpenAI error:", e)
            answer = "OpenAI failed to respond."
    
        st.subheader("💡 Answer")
        st.write(answer)

