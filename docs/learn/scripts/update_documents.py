"""
Document Attribute Updater
This script finds and updates specific attributes in Word documents
Useful for updating company names, addresses, or other recurring information
"""

from docx import Document
import os
from datetime import datetime
import shutil

def create_backup(file_path):
    """
    Creates a backup of the original file before modification
    """
    backup_dir = "document_backups"
    if not os.path.exists(backup_dir):
        os.makedirs(backup_dir)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = os.path.basename(file_path)
    backup_name = f"{os.path.splitext(filename)[0]}_backup_{timestamp}.docx"
    backup_path = os.path.join(backup_dir, backup_name)

    shutil.copy2(file_path, backup_path)
    return backup_path

def update_document_attribute(file_path, old_value, new_value, create_backup_copy=True):
    """
    Updates a specific attribute in a Word document
    """
    try:
        # Create backup if requested
        if create_backup_copy:
            backup_path = create_backup(file_path)
            print(f"  📁 Backup created: {backup_path}")

        # Open the document
        doc = Document(file_path)
        changes_made = 0

        # Search and replace in paragraphs
        for paragraph in doc.paragraphs:
            if old_value in paragraph.text:
                # Store the original formatting
                runs = paragraph.runs
                paragraph.clear()

                # Rebuild the paragraph with replacements
                full_text = ''.join([run.text for run in runs])
                new_text = full_text.replace(old_value, new_value)

                # Add the new text
                paragraph.add_run(new_text)
                changes_made += 1

        # Search and replace in tables
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    if old_value in cell.text:
                        cell.text = cell.text.replace(old_value, new_value)
                        changes_made += 1

        # Search and replace in headers
        for section in doc.sections:
            header = section.header
            for paragraph in header.paragraphs:
                if old_value in paragraph.text:
                    paragraph.text = paragraph.text.replace(old_value, new_value)
                    changes_made += 1

        # Search and replace in footers
        for section in doc.sections:
            footer = section.footer
            for paragraph in footer.paragraphs:
                if old_value in paragraph.text:
                    paragraph.text = paragraph.text.replace(old_value, new_value)
                    changes_made += 1

        # Save the document
        doc.save(file_path)

        return changes_made

    except Exception as e:
        print(f"  ❌ Error processing {file_path}: {e}")
        return 0

def batch_update_documents(directory, old_value, new_value, file_pattern="*.docx"):
    """
    Updates multiple documents in a directory
    """
    import glob

    # Find all matching documents
    if file_pattern == "*.docx":
        pattern = os.path.join(directory, "*.docx")
    else:
        pattern = os.path.join(directory, file_pattern)

    files = glob.glob(pattern)

    if not files:
        print(f"No files found matching pattern: {pattern}")
        return

    print(f"\nFound {len(files)} document(s) to update")
    print("-" * 40)

    total_changes = 0
    successful_files = 0

    for file_path in files:
        filename = os.path.basename(file_path)
        print(f"\n📄 Processing: {filename}")

        changes = update_document_attribute(file_path, old_value, new_value)

        if changes > 0:
            print(f"  ✓ Updated {changes} occurrence(s)")
            total_changes += changes
            successful_files += 1
        else:
            print(f"  → No changes needed")

    return total_changes, successful_files

def create_sample_documents(num_docs=7):
    """
    Creates sample documents for testing the update functionality
    """
    print("Creating sample documents for testing...")
    print("-" * 40)

    for i in range(1, num_docs + 1):
        doc = Document()

        # Add title
        doc.add_heading(f'Document {i} - Client Agreement', 0)

        # Add company information that we'll update later
        doc.add_paragraph('Company Information:')
        doc.add_paragraph('Company Name: OldCompany Inc.')
        doc.add_paragraph('Address: 123 Old Street, Old City, OC 12345')
        doc.add_paragraph('Phone: (555) 123-4567')
        doc.add_paragraph()

        # Add some sample content
        doc.add_heading('Terms and Conditions', 1)
        doc.add_paragraph(
            'This agreement is between OldCompany Inc. (hereinafter referred to as "Company") '
            'and the client. OldCompany Inc. provides professional services as outlined below.'
        )

        doc.add_paragraph()
        doc.add_paragraph('Services provided by OldCompany Inc.:')
        for service in ['Consulting', 'Development', 'Support']:
            doc.add_paragraph(f'• {service}', style='List Bullet')

        # Add footer with company name
        section = doc.sections[0]
        footer = section.footer
        footer.paragraphs[0].text = 'OldCompany Inc. - Confidential'

        # Save the document
        filename = f'SampleDoc{i:03d}.docx'
        doc.save(filename)
        print(f"✓ Created: {filename}")

    print(f"\n✅ Created {num_docs} sample documents")

def main_menu():
    """
    Interactive menu for document updates
    """
    print("\n" + "=" * 50)
    print("DOCUMENT ATTRIBUTE UPDATER")
    print("=" * 50)

    while True:
        print("\nOptions:")
        print("1. Create sample documents for testing")
        print("2. Update a single document")
        print("3. Update all documents in current directory")
        print("4. Update documents in a specific directory")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == '1':
            num = input("How many sample documents? (default: 7): ").strip()
            num = int(num) if num else 7
            create_sample_documents(num)

        elif choice == '2':
            file_path = input("Enter document path: ").strip()
            if os.path.exists(file_path):
                old_val = input("Text to find: ").strip()
                new_val = input("Replace with: ").strip()
                changes = update_document_attribute(file_path, old_val, new_val)
                print(f"\n✅ Updated {changes} occurrence(s) in {file_path}")
            else:
                print("❌ File not found")

        elif choice == '3':
            old_val = input("Text to find: ").strip()
            new_val = input("Replace with: ").strip()
            total, files = batch_update_documents(".", old_val, new_val)
            print(f"\n✅ Updated {total} occurrence(s) across {files} file(s)")

        elif choice == '4':
            directory = input("Enter directory path: ").strip()
            if os.path.exists(directory):
                old_val = input("Text to find: ").strip()
                new_val = input("Replace with: ").strip()
                total, files = batch_update_documents(directory, old_val, new_val)
                print(f"\n✅ Updated {total} occurrence(s) across {files} file(s)")
            else:
                print("❌ Directory not found")

        elif choice == '5':
            print("\nGoodbye! 👋")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    # Run the interactive menu
    main_menu()

    # Example of direct usage (uncomment to use):
    # batch_update_documents(".", "OldCompany Inc.", "NewCompany Corp.")