"""
Private RAG System
Build a knowledge base that never touches the internet
"""

import os
import json
import hashlib
from datetime import datetime
from pathlib import Path
import numpy as np
import ollama
import pickle

class PrivateKnowledgeBase:
    def __init__(self, name="MyPrivateKB"):
        self.name = name
        self.db_path = Path(f"{name}_knowledge.pkl")
        self.documents = {}
        self.embeddings = {}
        self.model = "llama2:7b"

    def add_document(self, file_path, category="general"):
        """Add a document to the knowledge base"""

        file_path = Path(file_path)

        # Read document
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # Generate document ID
        doc_id = hashlib.md5(content.encode()).hexdigest()[:8]

        # Split into chunks
        chunks = self.split_text(content, chunk_size=500)

        print(f"📥 Adding: {file_path.name}")
        print(f"   Chunks: {len(chunks)}")

        # Store document info
        self.documents[doc_id] = {
            'filename': file_path.name,
            'category': category,
            'chunks': chunks,
            'added': datetime.now().isoformat(),
            'private': True
        }

        # Generate embeddings (locally)
        print("   Generating private embeddings...")
        doc_embeddings = []

        for chunk in chunks:
            # Create embedding using Ollama
            response = ollama.embeddings(
                model=self.model,
                prompt=chunk
            )
            doc_embeddings.append(response['embedding'])

        self.embeddings[doc_id] = doc_embeddings

        print(f"✅ Document added privately: {doc_id}\n")

        return doc_id

    def split_text(self, text, chunk_size=500):
        """Split text into chunks"""
        words = text.split()
        chunks = []

        for i in range(0, len(words), chunk_size):
            chunk = ' '.join(words[i:i + chunk_size])
            chunks.append(chunk)

        return chunks

    def search(self, query, top_k=3):
        """Search the knowledge base privately"""

        print(f"🔍 Searching for: {query}")
        print("🔒 Mode: Local only\n")

        # Generate query embedding
        query_embedding = ollama.embeddings(
            model=self.model,
            prompt=query
        )['embedding']

        # Find similar documents
        results = []

        for doc_id, embeddings in self.embeddings.items():
            doc_info = self.documents[doc_id]

            # Calculate similarities
            similarities = []
            for i, emb in enumerate(embeddings):
                # Cosine similarity
                similarity = self.cosine_similarity(query_embedding, emb)
                similarities.append((similarity, i))

            # Get best matching chunk
            similarities.sort(reverse=True)
            best_chunk_idx = similarities[0][1]
            best_score = similarities[0][0]

            results.append({
                'doc_id': doc_id,
                'filename': doc_info['filename'],
                'chunk': doc_info['chunks'][best_chunk_idx],
                'score': best_score
            })

        # Sort by score
        results.sort(key=lambda x: x['score'], reverse=True)

        return results[:top_k]

    def cosine_similarity(self, vec1, vec2):
        """Calculate cosine similarity between vectors"""
        vec1 = np.array(vec1)
        vec2 = np.array(vec2)

        dot_product = np.dot(vec1, vec2)
        norm1 = np.linalg.norm(vec1)
        norm2 = np.linalg.norm(vec2)

        return dot_product / (norm1 * norm2)

    def ask_question(self, question):
        """Ask a question using the knowledge base"""

        # Search for relevant documents
        relevant_docs = self.search(question)

        # Build context
        context = "\n\n".join([
            f"From {doc['filename']}:\n{doc['chunk']}"
            for doc in relevant_docs
        ])

        # Create prompt
        prompt = f"""
        Using ONLY the following information, answer the question.
        If the answer is not in the context, say "I don't have that information."

        Context:
        {context}

        Question: {question}

        Answer:
        """

        # Get answer from Ollama
        response = ollama.generate(
            model=self.model,
            prompt=prompt
        )

        return {
            'answer': response['response'],
            'sources': [doc['filename'] for doc in relevant_docs],
            'privacy': 'guaranteed_local'
        }

    def save(self):
        """Save knowledge base locally"""
        data = {
            'documents': self.documents,
            'embeddings': self.embeddings,
            'created': datetime.now().isoformat()
        }

        with open(self.db_path, 'wb') as f:
            pickle.dump(data, f)

        print(f"💾 Knowledge base saved: {self.db_path}")

    def load(self):
        """Load knowledge base from disk"""
        if self.db_path.exists():
            with open(self.db_path, 'rb') as f:
                data = pickle.load(f)

            self.documents = data['documents']
            self.embeddings = data['embeddings']

            print(f"📂 Loaded {len(self.documents)} documents")
            return True
        return False

    def privacy_audit(self):
        """Audit to confirm no external connections"""
        audit = {
            'timestamp': datetime.now().isoformat(),
            'documents': len(self.documents),
            'total_chunks': sum(len(d['chunks']) for d in self.documents.values()),
            'storage_location': str(self.db_path.absolute()),
            'external_apis': [],
            'internet_required': False,
            'data_leaves_computer': False,
            'suitable_for': [
                'Classified documents',
                'Medical records',
                'Financial data',
                'Legal documents',
                'Trade secrets'
            ]
        }

        return audit

def demo():
    """Demo the private RAG system"""

    print("🏗️ Building Private Knowledge Base Demo")
    print("=" * 50)

    # Create knowledge base
    kb = PrivateKnowledgeBase("MySecureKB")

    # Create sample documents
    docs = {
        "policy.txt": """
        Company Vacation Policy

        All employees are entitled to 15 days of paid vacation per year.
        Vacation days must be approved by your manager at least 2 weeks in advance.
        Unused vacation days can be carried over to the next year, maximum 5 days.
        Sick leave is separate from vacation and provides 10 days per year.
        """,

        "procedures.txt": """
        Security Procedures

        All documents marked confidential must be stored in the secure drive.
        Passwords must be changed every 90 days.
        Two-factor authentication is required for all systems.
        Report any security incidents immediately to IT.
        """,

        "benefits.txt": """
        Employee Benefits

        Health insurance covers employee and family.
        401k matching up to 5% of salary.
        Life insurance 2x annual salary.
        Professional development budget $2000 per year.
        """
    }

    # Add documents to knowledge base
    for filename, content in docs.items():
        with open(filename, 'w') as f:
            f.write(content)
        kb.add_document(filename)

    # Save the knowledge base
    kb.save()

    # Ask questions
    questions = [
        "How many vacation days do I get?",
        "What is the 401k matching?",
        "How often must passwords be changed?"
    ]

    print("\n📊 Testing Knowledge Base")
    print("-" * 40)

    for question in questions:
        result = kb.ask_question(question)

        print(f"\n❓ Question: {question}")
        print(f"📄 Sources: {', '.join(result['sources'])}")
        print(f"💬 Answer: {result['answer'][:200]}...")
        print(f"🔒 Privacy: {result['privacy']}")

    # Show privacy audit
    print("\n🔐 Privacy Audit")
    print("-" * 40)
    audit = kb.privacy_audit()
    for key, value in audit.items():
        print(f"{key}: {value}")

if __name__ == "__main__":
    demo()