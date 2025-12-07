
import sys
import os
from datetime import datetime

from langchain_community.document_loaders import PyPDFLoader
from langchain_community.llms import Ollama
from langchain.chains.summarize import load_summarize_chain
from langchain.text_splitter import RecursiveCharacterTextSplitter

# --- Configuration ---
OLLAMA_BASE_URL = "http://host.docker.internal:11434"
OLLAMA_MODEL = "llama3"
SOURCE_DOCS_DIR = "/source_documents"
OUTPUT_DIR = "/app/docs/summaries"

# --- Main Script ---

def main(file_name):
    """The main function to process a single document."""
    input_path = os.path.join(SOURCE_DOCS_DIR, file_name)

    if not os.path.exists(input_path):
        print(f"Error: File not found at {input_path}")
        sys.exit(1)

    print(f"--- Starting summarization for: {file_name} ---")

    # 1. Load the document
    print(f"1. Loading document from {input_path}...")
    try:
        # For now, we only support PDF. More loaders can be added here.
        if file_name.lower().endswith('.pdf'):
            loader = PyPDFLoader(input_path)
        else:
            print(f"Error: Unsupported file type for {file_name}. Only .pdf is supported.")
            return
        
        docs = loader.load()
    except Exception as e:
        print(f"Error loading document: {e}")
        return

    # 2. Initialize the LLM
    llm = Ollama(model=OLLAMA_MODEL, base_url=OLLAMA_BASE_URL)

    # 3. Split text for long documents
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=4000, chunk_overlap=200)
    split_docs = text_splitter.split_documents(docs)

    # 4. Summarize using LangChain's map_reduce chain
    print("2. Summarizing document with Ollama... (This may take several minutes for large documents)")
    try:
        # The "map_reduce" chain is effective for large documents
        summary_chain = load_summarize_chain(llm, chain_type="map_reduce")
        summary = summary_chain.run(split_docs)
    except Exception as e:
        print(f"Error during summarization: {e}")
        print("Please ensure Ollama is running and the model '{OLLAMA_MODEL}' is available.")
        return

    # 5. Format and save the output
    print("3. Formatting and saving the summary as a Markdown file...")
    
    # Create a filename for the output
    base_name = os.path.splitext(file_name)[0]
    output_filename = f"{base_name}_summary.md"
    output_path = os.path.join(OUTPUT_DIR, output_filename)

    # Get today's date
    today_date = datetime.now().strftime("%Y-%m-%d")

    # Format the content using our General Knowledge template
    formatted_content = f"""# Summary of {base_name.replace('_', ' ').title()}

**Category:** `Summaries`
**Date Added:** {today_date}
**Source Document:** `{file_name}`

---

## Summary

{summary}

"""

    try:
        with open(output_path, 'w') as f:
            f.write(formatted_content)
        print(f"--- Success! Summary saved to: {output_path.replace('/app/', '')} ---")
    except Exception as e:
        print(f"Error saving file: {e}")

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: python ingest_and_summarize.py <file_name_in_source_documents_folder>")
        sys.exit(1)
    
    main(sys.argv[1])
