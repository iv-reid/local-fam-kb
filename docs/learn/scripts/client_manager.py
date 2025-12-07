"""
Client Document Management System
A complete system for managing client documents with templates and automation
"""

import os
import sys
from datetime import datetime
from pathlib import Path

# Import our other scripts
try:
    from create_word_template import create_client_template
    from create_client_folders import create_client_folders, create_folder_index
    from update_documents import batch_update_documents, update_document_attribute
    from docx import Document
except ImportError as e:
    print(f"Missing required module: {e}")
    print("\nPlease install required packages:")
    print("pip install python-docx")
    sys.exit(1)

class ClientManager:
    """
    Main class for managing client documents and folders
    """

    def __init__(self):
        self.base_path = "ClientManagement"
        self.template_path = os.path.join(self.base_path, "Templates")
        self.clients_path = os.path.join(self.base_path, "Clients")
        self.initialize_directories()

    def initialize_directories(self):
        """
        Create the main directory structure
        """
        directories = [
            self.base_path,
            self.template_path,
            self.clients_path,
            os.path.join(self.base_path, "Backups"),
            os.path.join(self.base_path, "Reports")
        ]

        for directory in directories:
            if not os.path.exists(directory):
                os.makedirs(directory)

    def create_new_client(self):
        """
        Create a new client folder with structure
        """
        print("\n" + "=" * 40)
        print("CREATE NEW CLIENT")
        print("=" * 40)

        client_name = input("Enter client identifier (e.g., Client008): ").strip()

        if not client_name:
            client_name = f"Client{datetime.now().strftime('%Y%m%d%H%M%S')}"

        client_path = os.path.join(self.clients_path, client_name)

        if os.path.exists(client_path):
            print(f"⚠ Client folder already exists: {client_name}")
            overwrite = input("Do you want to continue anyway? (y/n): ").lower()
            if overwrite != 'y':
                return

        # Create the folder structure
        subfolders = [
            "Documents",
            "Documents/Contracts",
            "Documents/Proposals",
            "Invoices",
            "Communications",
            "Projects"
        ]

        os.makedirs(client_path, exist_ok=True)
        for subfolder in subfolders:
            os.makedirs(os.path.join(client_path, subfolder), exist_ok=True)

        # Create welcome document
        self.create_welcome_doc(client_path, client_name)

        print(f"\n✅ Client folder created: {client_path}")
        return client_path

    def create_welcome_doc(self, client_path, client_name):
        """
        Create a welcome document for new clients
        """
        doc = Document()

        doc.add_heading(f'Welcome {client_name}', 0)
        doc.add_paragraph(f'Account created: {datetime.now().strftime("%B %d, %Y")}')
        doc.add_paragraph()

        doc.add_heading('Your Client Portal', 1)
        doc.add_paragraph('This folder contains all your project documents, communications, and invoices.')

        doc.add_heading('Folder Structure', 1)
        doc.add_paragraph('• Documents - All contracts and proposals')
        doc.add_paragraph('• Invoices - Billing and payment records')
        doc.add_paragraph('• Communications - Email and meeting records')
        doc.add_paragraph('• Projects - Active and completed projects')

        doc.add_heading('Contact Information', 1)
        doc.add_paragraph('Email: support@yourcompany.com')
        doc.add_paragraph('Phone: (555) 123-4567')
        doc.add_paragraph('Hours: Monday-Friday, 9 AM - 5 PM')

        welcome_path = os.path.join(client_path, 'Welcome.docx')
        doc.save(welcome_path)

    def generate_document_from_template(self):
        """
        Generate a new document from existing template
        """
        print("\n" + "=" * 40)
        print("GENERATE DOCUMENT FROM TEMPLATE")
        print("=" * 40)

        # List available templates
        templates = [f for f in os.listdir(self.template_path) if f.endswith('.docx')]

        if not templates:
            print("No templates found. Creating a default template...")
            template_file = os.path.join(self.template_path, "client_intake_template.docx")

            # Create the default template
            doc = Document()
            doc.add_heading('Client Intake Form', 0)
            doc.add_paragraph('Name: _____________________')
            doc.add_paragraph('Email: _____________________')
            doc.add_paragraph('Phone: _____________________')
            doc.add_paragraph('Project: _____________________')
            doc.save(template_file)
            templates = ["client_intake_template.docx"]

        print("\nAvailable templates:")
        for i, template in enumerate(templates, 1):
            print(f"{i}. {template}")

        choice = input("\nSelect template number: ").strip()

        try:
            template_index = int(choice) - 1
            if 0 <= template_index < len(templates):
                template_name = templates[template_index]
                template_path = os.path.join(self.template_path, template_name)

                # Ask for client
                client_name = input("Enter client name: ").strip()
                if not client_name:
                    client_name = "General"

                # Generate document
                output_name = f"{client_name}_{template_name.replace('.docx', '')}_{datetime.now().strftime('%Y%m%d')}.docx"
                output_path = os.path.join(self.clients_path, client_name, "Documents", output_name)

                # Ensure client folder exists
                os.makedirs(os.path.dirname(output_path), exist_ok=True)

                # Copy template to new document
                import shutil
                shutil.copy2(template_path, output_path)

                print(f"\n✅ Document generated: {output_path}")
                return output_path
            else:
                print("Invalid selection")
        except ValueError:
            print("Invalid input")

    def update_all_documents(self):
        """
        Update attributes across all documents
        """
        print("\n" + "=" * 40)
        print("UPDATE ALL DOCUMENTS")
        print("=" * 40)

        old_value = input("Text to find: ").strip()
        new_value = input("Replace with: ").strip()

        if not old_value:
            print("No text specified")
            return

        print(f"\nSearching for: '{old_value}'")
        print(f"Replacing with: '{new_value}'")

        confirm = input("\nProceed with update? (y/n): ").lower()
        if confirm != 'y':
            return

        # Update documents in all client folders
        total_changes = 0
        total_files = 0

        for client_dir in os.listdir(self.clients_path):
            client_path = os.path.join(self.clients_path, client_dir)
            if os.path.isdir(client_path):
                print(f"\n📁 Processing client: {client_dir}")
                doc_path = os.path.join(client_path, "Documents")

                if os.path.exists(doc_path):
                    changes, files = batch_update_documents(doc_path, old_value, new_value)
                    total_changes += changes
                    total_files += files

        print(f"\n✅ Update complete!")
        print(f"   Total changes: {total_changes}")
        print(f"   Files updated: {total_files}")

    def generate_report(self):
        """
        Generate a summary report of all clients
        """
        print("\n" + "=" * 40)
        print("GENERATING CLIENT REPORT")
        print("=" * 40)

        report_lines = []
        report_lines.append("CLIENT MANAGEMENT SYSTEM REPORT")
        report_lines.append("=" * 50)
        report_lines.append(f"Generated: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}")
        report_lines.append("")

        # Count clients
        clients = [d for d in os.listdir(self.clients_path)
                  if os.path.isdir(os.path.join(self.clients_path, d))]

        report_lines.append(f"Total Clients: {len(clients)}")
        report_lines.append("")
        report_lines.append("CLIENT DETAILS:")
        report_lines.append("-" * 30)

        for client in sorted(clients):
            client_path = os.path.join(self.clients_path, client)

            # Count documents
            total_docs = 0
            for root, dirs, files in os.walk(client_path):
                total_docs += len([f for f in files if f.endswith('.docx')])

            report_lines.append(f"\n{client}:")
            report_lines.append(f"  Documents: {total_docs}")
            report_lines.append(f"  Created: {datetime.fromtimestamp(os.path.getctime(client_path)).strftime('%B %d, %Y')}")

        # Save report
        report_name = f"Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        report_path = os.path.join(self.base_path, "Reports", report_name)

        with open(report_path, 'w') as f:
            f.write('\n'.join(report_lines))

        print(f"\n✅ Report saved: {report_path}")

        # Display report
        print("\n" + "=" * 50)
        for line in report_lines:
            print(line)

def display_menu():
    """
    Display the main menu
    """
    print("\n" + "=" * 50)
    print("    CLIENT DOCUMENT MANAGEMENT SYSTEM")
    print("=" * 50)
    print("1. Create New Client Folder")
    print("2. Generate Document from Template")
    print("3. Update All Documents")
    print("4. Create Multiple Client Folders")
    print("5. Generate System Report")
    print("6. Create New Template")
    print("7. Exit")
    print("-" * 50)

def main():
    """
    Main program loop
    """
    print("\n🚀 Starting Client Document Management System...")

    manager = ClientManager()

    while True:
        display_menu()
        choice = input("Enter your choice (1-7): ").strip()

        if choice == '1':
            manager.create_new_client()

        elif choice == '2':
            manager.generate_document_from_template()

        elif choice == '3':
            manager.update_all_documents()

        elif choice == '4':
            num = input("How many client folders? (default: 7): ").strip()
            num = int(num) if num else 7
            base_path = os.path.join(manager.clients_path, f"Batch_{datetime.now().strftime('%Y%m%d')}")
            create_client_folders(num)

        elif choice == '5':
            manager.generate_report()

        elif choice == '6':
            print("\nCreating new template...")
            template_path = os.path.join(manager.template_path, "new_template.docx")
            try:
                create_client_template()
                import shutil
                shutil.move("client_intake_template.docx", template_path)
                print(f"✅ Template saved to: {template_path}")
            except Exception as e:
                print(f"Error creating template: {e}")

        elif choice == '7':
            print("\n👋 Thank you for using Client Document Management System!")
            print("Goodbye!")
            break

        else:
            print("❌ Invalid choice. Please try again.")

        input("\nPress Enter to continue...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠ Program interrupted by user")
        print("Goodbye!")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")
        print("Please check your installation and try again.")