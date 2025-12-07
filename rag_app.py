
import streamlit as st
import ollama
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import DirectoryLoader
from langchain_community.vectorstores import faiss
from langchain_community.embeddings import OllamaEmbeddings

# --- Configuration ---
import os
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = "llama3"
DOCS_DIR = "docs"
FAISS_INDEX_PATH = "faiss_index"

# --- Helper Functions ---

def build_knowledge_base():
    """Loads documents, splits them, creates embeddings, and saves them to a FAISS index."""
    with st.spinner("Building knowledge base... This may take a moment."):
        try:
            loader = DirectoryLoader(DOCS_DIR, glob="**/*.md", recursive=True, show_progress=True)
            docs = loader.load()

            if not docs:
                st.error("No documents found in the 'docs' directory. Please add some Markdown files.")
                return

            text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
            splits = text_splitter.split_documents(docs)

            # Use Ollama embeddings, ensuring connection to host Ollama
            embeddings = OllamaEmbeddings(model=OLLAMA_MODEL, base_url=OLLAMA_BASE_URL)

            # Create and save the FAISS index
            vectorstore = faiss.FAISS.from_documents(splits, embeddings)
            vectorstore.save_local(FAISS_INDEX_PATH)
            st.success(f"Knowledge base built successfully! {len(splits)} document chunks indexed.")
            st.rerun() # Rerun to reflect the new state

        except Exception as e:
            st.error(f"An error occurred while building the knowledge base: {e}")
            st.info("Please ensure your local Ollama instance is running and accessible at the configured URL.")


def get_retriever():
    """Loads the FAISS index and returns a retriever."""
    try:
        embeddings = OllamaEmbeddings(model=OLLAMA_MODEL, base_url=OLLAMA_BASE_URL)
        vectorstore = faiss.FAISS.load_local(FAISS_INDEX_PATH, embeddings, allow_dangerous_deserialization=True)
        return vectorstore.as_retriever()
    except Exception as e:
        st.error(f"Failed to load knowledge base: {e}")
        return None

def format_docs(docs):
    """Formats retrieved documents for the prompt."""
    return "\n\n".join(doc.page_content for doc in docs)

# --- Streamlit App ---

st.set_page_config(
    page_title="Desert Reids Knowledge Base", 
    page_icon="🌵",
    layout="wide"
)
st.title("🌵 Desert Reids Knowledge Base")
st.markdown("*Your family's digital oasis of knowledge*")

# Add custom CSS for desert theme
st.markdown("""
<style>
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    
    .stApp {
        background: linear-gradient(135deg, #f4e4bc 0%, #f5deb3 100%);
    }
    
    .stChatMessage {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 10px;
        border-left: 4px solid #d2691e;
        box-shadow: 0 2px 8px rgba(210, 105, 30, 0.2);
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #d2691e 0%, #8b4513 100%);
        color: white;
        border: none;
        border-radius: 8px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #ff8c42 0%, #d2691e 100%);
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(210, 105, 30, 0.3);
    }
    
    .stTextInput > div > div > input {
        border: 2px solid #d2691e;
        border-radius: 8px;
        background: rgba(255, 255, 255, 0.9);
    }
    
    .stSuccess {
        background: linear-gradient(90deg, rgba(156, 175, 136, 0.2) 0%, transparent 100%);
        border-left: 4px solid #9caf88;
        border-radius: 8px;
    }
    
    .stError {
        background: linear-gradient(90deg, rgba(183, 65, 14, 0.2) 0%, transparent 100%);
        border-left: 4px solid #b7410e;
        border-radius: 8px;
    }
    
    .stWarning {
        background: linear-gradient(90deg, rgba(255, 215, 0, 0.2) 0%, transparent 100%);
        border-left: 4px solid #ffd700;
        border-radius: 8px;
    }
</style>
""", unsafe_allow_html=True)

try:
    # Check if the knowledge base exists
    # A simple check for the presence of index files
    import os
    if not os.path.exists(FAISS_INDEX_PATH):
        st.warning("Knowledge base not found.")
        if st.button("Build Knowledge Base"):
            build_knowledge_base()
    else:
        retriever = get_retriever()

        if retriever:
            st.success("Knowledge base loaded. You can now ask questions.")

            if "messages" not in st.session_state:
                st.session_state.messages = []

            for message in st.session_state.messages:
                with st.chat_message(message["role"]):
                    st.markdown(message["content"])

            if prompt := st.chat_input("Ask a question about your documents..."):
                st.session_state.messages.append({"role": "user", "content": prompt})
                with st.chat_message("user"):
                    st.markdown(prompt)

                with st.chat_message("assistant"):
                    with st.spinner("Thinking..."):
                        try:
                            # Retrieve relevant documents
                            retrieved_docs = retriever.invoke(prompt)
                            formatted_context = format_docs(retrieved_docs)

                            # Create the prompt for the LLM
                            formatted_prompt = f"Use the following context to answer the user's question. If you don't know the answer, just say that you don't know. Don't try to make up an answer.\n\nContext:\n{formatted_context}\n\nQuestion:\n{prompt}"

                            # Stream the response from Ollama
                            stream = ollama.chat(
                                model=OLLAMA_MODEL,
                                messages=[
                                    {"role": "system", "content": "You are a helpful assistant that answers questions based on the provided context."},
                                    {"role": "user", "content": formatted_prompt},
                                ],
                                stream=True,
                                options={"temperature": 0.1} # Lower temperature for more factual answers
                            )

                            response = st.write_stream(
                                (chunk["message"]["content"] for chunk in stream)
                            )
                            st.session_state.messages.append({"role": "assistant", "content": response})

                        except Exception as e:
                            st.error(f"An error occurred during chat: {e}")


except Exception as e:
    st.error(f"A critical error occurred: {e}")
    st.info("Please ensure Docker is running and the 'rag' service container has started correctly.")
