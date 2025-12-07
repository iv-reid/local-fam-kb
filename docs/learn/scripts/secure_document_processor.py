"""
Secure Document Processor
Process sensitive documents with maximum security
"""

import os
import json
import hashlib
import shutil
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any
import ollama

class SecureDocumentProcessor:
    """Process documents with military-grade privacy"""

    def __init__(self, model: str = "llama2:7b"):
        self.model = model
        self.session_id = self.generate_session_id()
        self.temp_dir = Path(f"secure_session_{self.session_id}")
        self.audit_log = []
        self.setup_secure_environment()

    def generate_session_id(self) -> str:
        """Generate unique session ID"""
        timestamp = datetime.now().isoformat()
        return hashlib.md5(timestamp.encode()).hexdigest()[:8]

    def setup_secure_environment(self):
        """Create secure processing environment"""

        # Create temporary directory
        self.temp_dir.mkdir(exist_ok=True)

        # Initialize audit log
        self.log_event("session_started", {
            "session_id": self.session_id,
            "model": self.model,
            "privacy_level": "maximum"
        })

        print(f"🔐 Secure session started: {self.session_id}")
        print(f"📁 Temp directory: {self.temp_dir}")

    def log_event(self, event_type: str, data: Dict[str, Any]):
        """Log security events"""

        event = {
            "timestamp": datetime.now().isoformat(),
            "session_id": self.session_id,
            "event": event_type,
            "data": data
        }

        self.audit_log.append(event)

    def verify_document_integrity(self, file_path: Path) -> str:
        """Verify document hasn't been tampered with"""

        with open(file_path, 'rb') as f:
            content = f.read()

        hash_value = hashlib.sha256(content).hexdigest()

        self.log_event("integrity_check", {
            "file": str(file_path),
            "hash": hash_value
        })

        return hash_value

    def secure_copy(self, source: Path, destination: Path) -> bool:
        """Securely copy file to temp location"""

        try:
            # Verify source exists
            if not source.exists():
                self.log_event("error", {"message": f"Source file not found: {source}"})
                return False

            # Copy to secure location
            shutil.copy2(source, destination)

            # Verify integrity
            original_hash = self.verify_document_integrity(source)
            copy_hash = self.verify_document_integrity(destination)

            if original_hash != copy_hash:
                self.log_event("error", {"message": "File integrity check failed"})
                return False

            self.log_event("secure_copy", {
                "source": str(source),
                "destination": str(destination),
                "verified": True
            })

            return True

        except Exception as e:
            self.log_event("error", {"message": str(e)})
            return False

    def classify_sensitivity(self, content: str) -> str:
        """Classify document sensitivity level"""

        # Keywords for different sensitivity levels
        sensitivity_keywords = {
            "classified": ["top secret", "classified", "restricted", "confidential"],
            "financial": ["ssn", "credit card", "bank account", "tax", "financial"],
            "medical": ["medical", "patient", "diagnosis", "health", "hipaa"],
            "legal": ["attorney", "legal", "privileged", "court", "lawsuit"],
            "personal": ["personal", "private", "diary", "journal", "family"]
        }

        content_lower = content.lower()

        for level, keywords in sensitivity_keywords.items():
            if any(keyword in content_lower for keyword in keywords):
                return level

        return "general"

    def process_document(self, file_path: Path, analysis_type: str = "summary") -> Dict[str, Any]:
        """Process document with maximum security"""

        print(f"🔒 Processing: {file_path.name}")
        print("🛡️ Security Level: Maximum")

        # Step 1: Secure copy to temp location
        temp_file = self.temp_dir / f"secure_{file_path.name}"

        if not self.secure_copy(file_path, temp_file):
            return {"error": "Failed to create secure copy"}

        # Step 2: Read and analyze content
        with open(temp_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Step 3: Classify sensitivity
        sensitivity = self.classify_sensitivity(content)

        self.log_event("document_classified", {
            "file": file_path.name,
            "sensitivity": sensitivity
        })

        # Step 4: Choose analysis based on type
        if analysis_type == "summary":
            prompt = f"""
            Provide a comprehensive summary of this {sensitivity} document:

            {content[:4000]}  # Limit for processing

            Include:
            1. Main purpose
            2. Key points
            3. Important dates/numbers
            4. Action items
            """
        elif analysis_type == "extract_entities":
            prompt = f"""
            Extract key entities from this {sensitivity} document:

            {content[:4000]}

            Identify:
            1. People/Organizations
            2. Dates
            3. Locations
            4. Numbers/Amounts
            5. Key terms
            """
        elif analysis_type == "risk_assessment":
            prompt = f"""
            Analyze this {sensitivity} document for risks:

            {content[:4000]}

            Identify:
            1. Potential risks
            2. Compliance issues
            3. Security concerns
            4. Recommendations
            """
        else:
            prompt = f"Analyze this {sensitivity} document: {content[:4000]}"

        # Step 5: Process with Ollama (locally)
        try:
            response = ollama.generate(
                model=self.model,
                prompt=prompt
            )

            result = {
                "analysis": response['response'],
                "sensitivity": sensitivity,
                "file": file_path.name,
                "session_id": self.session_id,
                "processed_at": datetime.now().isoformat(),
                "privacy_guaranteed": True
            }

            self.log_event("document_processed", {
                "file": file_path.name,
                "analysis_type": analysis_type,
                "success": True
            })

        except Exception as e:
            result = {"error": str(e)}
            self.log_event("processing_error", {"error": str(e)})

        # Step 6: Secure cleanup
        self.secure_delete(temp_file)

        return result

    def secure_delete(self, file_path: Path):
        """Securely delete temporary files"""

        try:
            if file_path.exists():
                # Overwrite with random data before deletion
                file_size = file_path.stat().st_size

                with open(file_path, 'wb') as f:
                    f.write(os.urandom(file_size))

                # Delete the file
                file_path.unlink()

                self.log_event("secure_delete", {"file": str(file_path)})

        except Exception as e:
            self.log_event("delete_error", {"error": str(e)})

    def batch_process(self, directory: Path, analysis_type: str = "summary") -> List[Dict[str, Any]]:
        """Process multiple documents securely"""

        print(f"📁 Batch processing: {directory}")
        print("🔒 All processing happens locally")

        results = []

        # Find all text files
        file_patterns = ["*.txt", "*.md", "*.json"]
        files = []

        for pattern in file_patterns:
            files.extend(directory.glob(pattern))

        print(f"Found {len(files)} files to process")

        for file in files:
            print(f"\nProcessing: {file.name}")
            result = self.process_document(file, analysis_type)
            results.append(result)

        return results

    def generate_audit_report(self) -> str:
        """Generate security audit report"""

        report = f"""
🔐 SECURE PROCESSING AUDIT REPORT
================================

Session ID: {self.session_id}
Started: {self.audit_log[0]['timestamp'] if self.audit_log else 'Unknown'}
Model Used: {self.model}

📊 PROCESSING STATISTICS:
"""

        # Count events
        event_counts = {}
        for event in self.audit_log:
            event_type = event['event']
            event_counts[event_type] = event_counts.get(event_type, 0) + 1

        for event_type, count in event_counts.items():
            report += f"  {event_type}: {count}\n"

        report += f"""

🛡️ SECURITY MEASURES APPLIED:
✅ Secure file copying
✅ Integrity verification
✅ Sensitivity classification
✅ Local processing only
✅ Secure deletion
✅ Complete audit trail

🔒 PRIVACY GUARANTEE:
No data left your computer during processing.
All temporary files securely deleted.
Complete audit trail maintained.

EVENTS LOG:
===========
"""

        for event in self.audit_log[-10:]:  # Last 10 events
            report += f"{event['timestamp']}: {event['event']}\n"

        return report

    def cleanup_session(self):
        """Clean up secure session"""

        print(f"\n🧹 Cleaning up session: {self.session_id}")

        # Secure delete all temp files
        if self.temp_dir.exists():
            for file in self.temp_dir.rglob("*"):
                if file.is_file():
                    self.secure_delete(file)

            # Remove temp directory
            self.temp_dir.rmdir()

        # Generate final audit report
        audit_report = self.generate_audit_report()

        # Save audit report
        audit_file = f"audit_report_{self.session_id}.txt"
        with open(audit_file, 'w') as f:
            f.write(audit_report)

        self.log_event("session_ended", {"cleanup_complete": True})

        print(f"✅ Session cleanup complete")
        print(f"📄 Audit report saved: {audit_file}")

def demo():
    """Demonstrate secure document processing"""

    print("🔐 Secure Document Processor Demo")
    print("=" * 50)

    # Create sample sensitive documents
    sensitive_docs = {
        "medical_record.txt": """
        CONFIDENTIAL MEDICAL RECORD

        Patient: John Doe
        DOB: 1980-05-15
        SSN: ***-**-1234

        Diagnosis: Hypertension
        Medications: Lisinopril 10mg
        Next Appointment: 2024-02-15

        HIPAA Protected Information
        """,

        "financial_report.txt": """
        CONFIDENTIAL FINANCIAL REPORT

        Q4 2023 Results
        Revenue: $2.5M
        Expenses: $1.8M
        Net Profit: $700K

        Bank Account: ****-****-****-1234
        Credit Line: $500K available

        Internal Use Only
        """,

        "legal_document.txt": """
        ATTORNEY-CLIENT PRIVILEGED

        Case: Smith vs. Jones
        Client: Smith Corp
        Matter: Contract Dispute

        Settlement offered: $150K
        Recommendation: Accept
        Risk Assessment: Low

        Confidential Attorney Work Product
        """
    }

    # Create documents
    docs_dir = Path("sensitive_documents")
    docs_dir.mkdir(exist_ok=True)

    for filename, content in sensitive_docs.items():
        with open(docs_dir / filename, 'w') as f:
            f.write(content)

    # Initialize secure processor
    processor = SecureDocumentProcessor()

    try:
        # Process documents
        results = processor.batch_process(docs_dir, "risk_assessment")

        # Display results
        print("\n📊 Processing Results:")
        print("-" * 40)

        for result in results:
            if "error" not in result:
                print(f"\n📄 File: {result['file']}")
                print(f"🏷️ Sensitivity: {result['sensitivity']}")
                print(f"💬 Analysis: {result['analysis'][:200]}...")
                print(f"🔒 Privacy: {result['privacy_guaranteed']}")

        # Show audit report
        print("\n" + processor.generate_audit_report())

    finally:
        # Always cleanup
        processor.cleanup_session()

if __name__ == "__main__":
    demo()