"""
Client Intake Form Template Creator
This script creates a professional Word document template for client information
"""

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from datetime import datetime

def create_client_template():
    # Create a new Document
    doc = Document()

    # Add title
    title = doc.add_heading('Client Intake Form', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Add date
    date_paragraph = doc.add_paragraph()
    date_paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    date_paragraph.add_run(f'Date: {datetime.now().strftime("%B %d, %Y")}')

    # Add a line break
    doc.add_paragraph()

    # Client Information Section
    doc.add_heading('Client Information', level=1)

    # Create fields with placeholders
    fields = [
        ('Full Name', '________________________________'),
        ('Email Address', '________________________________'),
        ('Phone Number', '________________________________'),
        ('Street Address', '________________________________'),
        ('City, State, ZIP', '________________________________'),
        ('Company Name', '________________________________'),
        ('Position/Title', '________________________________')
    ]

    for label, placeholder in fields:
        p = doc.add_paragraph()
        p.add_run(f'{label}: ').bold = True
        p.add_run(placeholder)
        doc.add_paragraph()  # Add spacing

    # Project Information Section
    doc.add_heading('Project Information', level=1)

    # Project Type checkboxes
    doc.add_paragraph('Project Type:')
    project_types = [
        'Consulting',
        'Development',
        'Design',
        'Support',
        'Other: ________________'
    ]

    for ptype in project_types:
        p = doc.add_paragraph(style='List Bullet')
        p.add_run(f'☐ {ptype}')

    doc.add_paragraph()

    # Project Description
    doc.add_paragraph('Project Description:').add_run().bold = True

    # Add lines for description
    for _ in range(5):
        doc.add_paragraph('_' * 70)

    doc.add_paragraph()

    # Budget Range
    doc.add_heading('Budget Information', level=1)
    doc.add_paragraph('Estimated Budget Range:')
    budget_ranges = [
        '$1,000 - $5,000',
        '$5,000 - $10,000',
        '$10,000 - $25,000',
        '$25,000 - $50,000',
        '$50,000+'
    ]

    for budget in budget_ranges:
        p = doc.add_paragraph(style='List Bullet')
        p.add_run(f'☐ {budget}')

    doc.add_paragraph()

    # Timeline
    doc.add_heading('Project Timeline', level=1)
    timeline_fields = [
        ('Desired Start Date', '________________________________'),
        ('Expected Completion Date', '________________________________'),
        ('Is this deadline flexible?', '☐ Yes  ☐ No')
    ]

    for label, field in timeline_fields:
        p = doc.add_paragraph()
        p.add_run(f'{label}: ').bold = True
        p.add_run(field)
        doc.add_paragraph()

    # Additional Notes
    doc.add_heading('Additional Notes', level=1)
    for _ in range(5):
        doc.add_paragraph('_' * 70)

    # Footer
    doc.add_page_break()

    # Agreement section
    doc.add_heading('Agreement and Signature', level=1)
    doc.add_paragraph(
        'I confirm that the information provided above is accurate and complete.'
    )
    doc.add_paragraph()

    signature_fields = [
        ('Client Signature', '________________________________'),
        ('Print Name', '________________________________'),
        ('Date', '________________________________')
    ]

    for label, field in signature_fields:
        p = doc.add_paragraph()
        p.add_run(f'{label}: ').bold = True
        p.add_run(field)
        doc.add_paragraph()

    # Save the document
    filename = 'client_intake_template.docx'
    doc.save(filename)
    print(f"✓ Template created successfully: {filename}")
    return filename

if __name__ == "__main__":
    print("Creating Client Intake Form Template...")
    print("-" * 40)

    try:
        filename = create_client_template()
        print("\nNext steps:")
        print("1. Open the template in Microsoft Word")
        print("2. Customize the fields as needed")
        print("3. Save as a template for future use")
    except Exception as e:
        print(f"Error creating template: {e}")
        print("\nMake sure you have python-docx installed:")
        print("pip install python-docx")