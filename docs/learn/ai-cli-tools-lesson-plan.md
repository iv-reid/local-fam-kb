# AI Command Line Tools for Windows: A Beginner's Complete Guide

## Course Overview
This lesson plan teaches non-technical users how to install and use AI command-line tools on Windows. You'll learn to use Claude Code, Gemini, and Codex to automate document creation and management tasks.

## Learning Objectives
By the end of this course, you will be able to:
1. Install and configure AI CLI tools on Windows
2. Use AI tools to create document templates
3. Automate folder creation for multiple clients
4. Modify documents programmatically using Python scripts
5. Understand basic command-line navigation

## Prerequisites
- Windows 10 or 11 computer
- Administrator access to install software
- Internet connection for downloads
- Basic computer skills (using mouse, keyboard, opening programs)

---

# Module 1: Understanding Command Line Basics

## What is a Command Line?
The command line (also called Terminal or Command Prompt) is like texting with your computer. Instead of clicking buttons, you type commands to tell the computer what to do.

### Key Terms Made Simple:
- **CLI (Command Line Interface)**: A text-based way to control your computer
- **Terminal**: The program where you type commands
- **Command**: An instruction you give to the computer
- **Path**: The address of a file or folder on your computer
- **Directory**: Another word for folder

## Opening Windows Terminal

### Method 1: Using Search (Easiest)
1. Click the Windows Start button
2. Type "Terminal" or "Command Prompt"
3. Click on "Windows Terminal" or "Command Prompt"

### Method 2: Using Keyboard Shortcut
1. Press `Windows Key + R`
2. Type `cmd` and press Enter

### Your First Commands
Try these simple commands (type and press Enter):
```
dir
```
This shows files in your current folder

```
cd Desktop
```
This moves you to your Desktop folder

```
cd ..
```
This goes back up one folder

---

# Module 2: Setting Up Python Environment

## Why Python?
Python is a friendly programming language that works well with AI tools. Think of it as the translator between you and the AI.

## Step-by-Step Python Installation

### Step 1: Download Python
1. Open your web browser
2. Go to: https://www.python.org/downloads/
3. Click the big yellow "Download Python" button
4. Save the file (it will be named something like python-3.12.x.exe)

### Step 2: Install Python
1. Find the downloaded file (usually in Downloads folder)
2. Double-click to run it
3. **IMPORTANT**: Check the box that says "Add Python to PATH"
4. Click "Install Now"
5. Wait for installation (about 2-3 minutes)
6. Click "Close" when done

### Step 3: Verify Installation
1. Open a new Terminal window
2. Type this command:
```
python --version
```
3. You should see something like: `Python 3.12.1`
4. If you see an error, restart your computer and try again

### Step 4: Install Required Python Libraries
In Terminal, type these commands one at a time:
```
pip install python-docx
```
Wait for completion, then:
```
pip install openpyxl
```
Wait for completion, then:
```
pip install pandas
```

### What These Libraries Do:
- **python-docx**: Creates and modifies Word documents
- **openpyxl**: Works with Excel files
- **pandas**: Handles data and tables

---

# Module 3: Installing Claude Code

## What is Claude Code?
Claude Code is an AI assistant that helps you write and understand code directly from your terminal.

## Installation Process

### Step 1: Check System Requirements
1. Open Terminal
2. Type: `winver` and press Enter
3. Verify you have Windows 10 or 11

### Step 2: Install Node.js (Required for Claude Code)
1. Go to: https://nodejs.org/
2. Download the "LTS" version (the big green button)
3. Run the installer
4. Click "Next" through all screens (default options are fine)
5. Click "Install"
6. Click "Finish"

### Step 3: Verify Node.js Installation
1. Close and reopen Terminal
2. Type: `node --version`
3. You should see a version number like: `v20.11.0`

### Step 4: Install Claude Code
1. In Terminal, type:
```
npm install -g @anthropic-ai/claude-cli
```
2. Wait for installation (3-5 minutes)

### Step 5: Set Up Claude Code
1. Get your API key:
   - Go to: https://console.anthropic.com/
   - Sign up or log in
   - Click "API Keys" in sidebar
   - Click "Create Key"
   - Copy the key (starts with "sk-ant-")

2. Configure Claude Code:
```
claude-cli config
```
3. Paste your API key when asked
4. Press Enter to confirm

### Step 6: Test Claude Code
Type:
```
claude-cli "Hello, can you help me?"
```
You should get a friendly response!

## Common Issues and Solutions

### Issue: "command not found"
**Solution**: Restart Terminal and try again

### Issue: "npm is not recognized"
**Solution**: Reinstall Node.js and make sure to restart Terminal

### Issue: API key error
**Solution**: Make sure you copied the entire key including "sk-ant-"

---

# Module 4: Installing Gemini CLI

## What is Gemini CLI?
Gemini is Google's AI that can help with coding and document tasks.

## Installation Process

### Step 1: Install Python Package
In Terminal, type:
```
pip install google-generativeai
```

### Step 2: Get Gemini API Key
1. Go to: https://makersuite.google.com/app/apikey
2. Sign in with Google account
3. Click "Create API Key"
4. Copy the key

### Step 3: Create Configuration File
1. Open Notepad
2. Type:
```
GEMINI_API_KEY=your-api-key-here
```
3. Replace `your-api-key-here` with your actual key
4. Save as: `gemini_config.txt` in your Documents folder

### Step 4: Create Gemini CLI Script
1. Open Notepad
2. Copy this code:
```python
import os
import sys
import google.generativeai as genai

# Read API key from config
config_path = os.path.expanduser("~/Documents/gemini_config.txt")
with open(config_path, 'r') as f:
    api_key = f.read().strip().split('=')[1]

genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-pro')

if len(sys.argv) > 1:
    prompt = ' '.join(sys.argv[1:])
    response = model.generate_content(prompt)
    print(response.text)
else:
    print("Please provide a prompt")
```
3. Save as: `gemini_cli.py` in your Documents folder

### Step 5: Test Gemini
In Terminal:
```
cd Documents
python gemini_cli.py "Hello Gemini"
```

---

# Module 5: Installing OpenAI Codex CLI

## What is Codex?
Codex is OpenAI's AI specialized in understanding and writing code.

## Installation Process

### Step 1: Install OpenAI Package
```
pip install openai
```

### Step 2: Get OpenAI API Key
1. Go to: https://platform.openai.com/
2. Sign up or log in
3. Click your profile icon (top right)
4. Select "View API keys"
5. Click "Create new secret key"
6. Copy the key

### Step 3: Create Codex CLI Script
1. Open Notepad
2. Copy this code:
```python
import os
import sys
from openai import OpenAI

# Read API key
api_key = input("Enter your OpenAI API key: ")
client = OpenAI(api_key=api_key)

if len(sys.argv) > 1:
    prompt = ' '.join(sys.argv[1:])
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )
    print(response.choices[0].message.content)
else:
    print("Please provide a prompt")
```
3. Save as: `codex_cli.py` in Documents

### Step 4: Test Codex
```
cd Documents
python codex_cli.py "Hello Codex"
```

---

# Module 6: Practical Exercise 1 - Creating Word Template with Claude Code

## Objective
Create a client intake form template using Claude Code.

## Step-by-Step Instructions

### Step 1: Create Project Folder
1. Open Terminal
2. Type these commands:
```
cd Documents
mkdir ClientDocuments
cd ClientDocuments
```

### Step 2: Use Claude Code to Create Template
1. Type this command (all on one line):
```
claude-cli "Create a Python script that makes a Word document template for a client intake form with fields for name, email, phone, address, and project description"
```

2. Claude will generate code. Copy it.

### Step 3: Save the Generated Code
1. Open Notepad
2. Paste the code
3. Save as: `create_template.py`

### Step 4: Run the Script
```
python create_template.py
```

### Expected Output
A Word document named "client_intake_template.docx" with formatted fields.

## Understanding What Happened
- Claude Code understood your request
- It wrote Python code using the python-docx library
- The code created a structured Word document
- You can now use this template for all clients

---

# Module 7: Practical Exercise 2 - Creating Folder Structure with Gemini

## Objective
Create organized folders for 7 different clients without sharing personal information.

## Step-by-Step Instructions

### Step 1: Ask Gemini for Help
```
cd Documents
python gemini_cli.py "Write a Python script that creates folders for 7 clients named Client1 through Client7, each with subfolders for Documents, Invoices, and Communications"
```

### Step 2: Save Generated Code
1. Copy Gemini's code
2. Open Notepad
3. Paste the code
4. Save as: `create_folders.py`

### Step 3: Review the Code
The code should look similar to:
```python
import os

base_path = "ClientFolders"
os.makedirs(base_path, exist_ok=True)

for i in range(1, 8):
    client_folder = os.path.join(base_path, f"Client{i}")
    os.makedirs(client_folder, exist_ok=True)

    subfolders = ["Documents", "Invoices", "Communications"]
    for subfolder in subfolders:
        subfolder_path = os.path.join(client_folder, subfolder)
        os.makedirs(subfolder_path, exist_ok=True)

print("Folder structure created successfully!")
```

### Step 4: Run the Script
```
python create_folders.py
```

### Step 5: Verify Creation
```
dir ClientFolders
```

## What You Learned
- How to use AI to generate organizational scripts
- Creating multiple folders automatically
- Maintaining privacy by using generic names
- Saving time with automation

---

# Module 8: Practical Exercise 3 - Modifying Templates with Codex

## Objective
Create a script that updates a document attribute across multiple files.

## Step-by-Step Instructions

### Step 1: Create Sample Documents
First, let's create some test documents:
```
python codex_cli.py "Write a Python script that creates 7 Word documents with a company name field set to 'OldCompany' and saves them as Doc1.docx through Doc7.docx"
```

### Step 2: Save Creation Script
1. Copy the code
2. Save as: `create_test_docs.py`
3. Run it: `python create_test_docs.py`

### Step 3: Create Modification Script
```
python codex_cli.py "Write a Python script that opens all .docx files in the current folder and replaces 'OldCompany' with 'NewCompany' then saves the changes"
```

### Step 4: Save Modification Script
1. Copy the code
2. Save as: `update_company_name.py`

### Step 5: Expected Code Structure
```python
from docx import Document
import os

def update_company_name(old_name, new_name):
    # Get all .docx files
    files = [f for f in os.listdir('.') if f.endswith('.docx')]

    for file in files:
        doc = Document(file)

        # Search and replace in paragraphs
        for paragraph in doc.paragraphs:
            if old_name in paragraph.text:
                paragraph.text = paragraph.text.replace(old_name, new_name)

        # Save changes
        doc.save(file)
        print(f"Updated {file}")

# Run the update
update_company_name("OldCompany", "NewCompany")
print("All documents updated!")
```

### Step 6: Run the Update
```
python update_company_name.py
```

## Understanding the Process
- The script finds all Word documents
- Opens each one programmatically
- Searches for specific text
- Replaces it with new text
- Saves the changes automatically

---

# Module 9: Combining All Three Tools

## Real-World Scenario
Let's create a complete client management system using all three AI tools together.

### Step 1: Planning with Claude Code
```
claude-cli "Create a project plan for a simple client document management system with templates, folders, and automated updates"
```

### Step 2: Implementation with Gemini
```
python gemini_cli.py "Create the folder structure code based on this plan: [paste Claude's plan]"
```

### Step 3: Automation with Codex
```
python codex_cli.py "Create scripts to automate document updates based on this structure: [paste folder structure]"
```

## Creating a Master Control Script

### Step 1: Ask Claude for Integration
```
claude-cli "Write a Python script that presents a menu to: 1) Create new client folder, 2) Generate document from template, 3) Update all documents, 4) Exit"
```

### Step 2: Save as Master Script
Save the generated code as: `client_manager.py`

### Example Menu Structure:
```python
def main_menu():
    while True:
        print("\n=== Client Document Manager ===")
        print("1. Create New Client Folder")
        print("2. Generate Document from Template")
        print("3. Update All Documents")
        print("4. Exit")

        choice = input("\nEnter your choice (1-4): ")

        if choice == '1':
            create_client_folder()
        elif choice == '2':
            generate_document()
        elif choice == '3':
            update_documents()
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please try again")
```

---

# Module 10: Troubleshooting Guide

## Common Problems and Solutions

### Problem 1: "Python is not recognized"
**Solution:**
1. Restart your computer
2. Reinstall Python with "Add to PATH" checked
3. Open new Terminal window

### Problem 2: "pip is not recognized"
**Solution:**
```
python -m pip install [package_name]
```

### Problem 3: API Key Errors
**Solution:**
- Check for extra spaces in key
- Ensure key is complete (no missing characters)
- Verify key hasn't expired

### Problem 4: Permission Denied
**Solution:**
1. Run Terminal as Administrator
2. Right-click Terminal icon
3. Select "Run as administrator"

### Problem 5: Module Not Found
**Solution:**
```
pip list
```
Check if module is installed, if not:
```
pip install [module_name]
```

## Getting Help

### Where to Find Answers:
1. **Error Messages**: Read them carefully - they often tell you exactly what's wrong
2. **AI Assistants**: Ask Claude Code, Gemini, or Codex to explain errors
3. **Documentation**: Each tool has online guides
4. **Community**: Stack Overflow for programming questions

### How to Ask for Help:
When asking for help, provide:
1. What you were trying to do
2. The exact command you typed
3. The complete error message
4. What you've already tried

---

# Module 11: Best Practices and Tips

## Organization Tips
1. **Create a Main Project Folder**
   - Keep all scripts in one place
   - Name files descriptively
   - Add dates to versions

2. **Document Your Work**
   - Keep a notes.txt file
   - Record what each script does
   - Note any customizations

3. **Backup Regularly**
   - Copy important scripts to cloud storage
   - Keep original templates safe
   - Version your modifications

## Security Best Practices
1. **Protect API Keys**
   - Never share them
   - Don't post them online
   - Store them in separate config files

2. **Be Careful with Scripts**
   - Understand what code does before running
   - Test on sample data first
   - Keep backups before modifications

3. **Privacy Considerations**
   - Use generic names for practice
   - Don't include real client data in tests
   - Clear test data when done

## Efficiency Tips
1. **Create Shortcuts**
   - Save frequently used commands
   - Make batch files for complex operations
   - Use Tab key for autocomplete

2. **Learn Keyboard Shortcuts**
   - `Ctrl+C`: Copy
   - `Ctrl+V`: Paste
   - `Up Arrow`: Previous command
   - `Tab`: Autocomplete

3. **Build a Library**
   - Save useful scripts
   - Modify rather than recreate
   - Share safe scripts with team

---

# Module 12: Next Steps and Advanced Topics

## Congratulations!
You've learned to:
- Install and use three AI CLI tools
- Create and modify documents programmatically
- Automate repetitive tasks
- Troubleshoot common issues

## Where to Go Next

### Immediate Next Steps:
1. Practice with your own templates
2. Create more complex folder structures
3. Combine multiple scripts
4. Experiment with different prompts

### Advanced Topics to Explore:
1. **Database Integration**
   - Store client info in databases
   - Generate reports automatically

2. **Email Automation**
   - Send documents automatically
   - Create email templates

3. **Web Integration**
   - Upload to cloud storage
   - Create web forms

4. **Scheduling**
   - Run scripts automatically
   - Set up regular backups

## Resources for Continued Learning

### Online Courses:
- Python for Beginners (free on YouTube)
- Automate the Boring Stuff with Python
- Command Line Basics

### Documentation:
- Claude Code: https://www.anthropic.com/claude
- Google Gemini: https://ai.google.dev/
- OpenAI: https://platform.openai.com/docs

### Communities:
- r/learnpython on Reddit
- Python Discord servers
- Local coding meetups

## Final Project Challenge

Create a complete client onboarding system that:
1. Creates a new client folder structure
2. Generates welcome documents from templates
3. Customizes documents with client information
4. Archives old client data
5. Produces a summary report

Use all three AI tools to help you build this system!

---

# Appendix A: Quick Reference Commands

## Terminal Navigation
```bash
dir                 # List files
cd FolderName       # Enter folder
cd ..               # Go up one level
mkdir NewFolder     # Create folder
del filename.txt    # Delete file
cls                 # Clear screen
```

## Python Commands
```bash
python --version            # Check Python version
pip install package-name    # Install package
pip list                   # List installed packages
python script.py           # Run Python script
```

## AI CLI Commands
```bash
claude-cli "prompt"                    # Use Claude Code
python gemini_cli.py "prompt"          # Use Gemini
python codex_cli.py "prompt"           # Use Codex
```

## File Operations in Python
```python
# Read file
with open('file.txt', 'r') as f:
    content = f.read()

# Write file
with open('file.txt', 'w') as f:
    f.write('content')

# Create folder
import os
os.makedirs('folder_name', exist_ok=True)
```

---

# Appendix B: Glossary

**API (Application Programming Interface)**: A way for programs to talk to each other

**API Key**: A password that lets you use an AI service

**CLI (Command Line Interface)**: Text-based computer control

**Directory**: A folder on your computer

**Environment Variable**: A setting your computer remembers

**Function**: A reusable piece of code

**Library**: Pre-written code you can use

**Module**: A Python file with useful functions

**Package**: A collection of modules

**Path**: The location of a file or folder

**Pip**: Python's tool for installing packages

**Prompt**: The question or instruction you give to AI

**Python**: A programming language that's easy to learn

**Script**: A file containing code to run

**Terminal**: The program where you type commands

**Variable**: A container that stores information

---

# Certificate of Completion Template

Upon completing all modules and exercises, you've earned:

```
================================
   CERTIFICATE OF COMPLETION
    AI CLI Tools Mastery
================================

This certifies that

    [YOUR NAME]

has successfully completed the
AI Command Line Tools course,
demonstrating proficiency in:

✓ Claude Code Installation & Usage
✓ Gemini CLI Configuration
✓ Codex Integration
✓ Python Automation
✓ Document Management
✓ Folder Organization

Date: _____________

Keep learning and automating!
================================
```

## How to Claim Your Certificate:
1. Complete all 3 practical exercises
2. Successfully run the master control script
3. Print this certificate
4. Write your name and date
5. Share your success!

---

# Support and Feedback

## Getting Additional Help
If you encounter issues not covered in this guide:

1. **Review the Troubleshooting Section** (Module 10)
2. **Ask the AI for Help**:
   ```
   claude-cli "I'm getting this error: [paste error]. How do I fix it?"
   ```
3. **Check Online Resources**:
   - Stack Overflow
   - Official documentation
   - YouTube tutorials

## Providing Feedback
Your feedback helps improve this course:
- What was most helpful?
- What was confusing?
- What would you add?

## Stay Updated
Technology changes quickly. Check for updates:
- New AI features
- Updated installation methods
- Enhanced capabilities

Remember: Everyone starts as a beginner. Be patient with yourself, celebrate small wins, and keep practicing!

---

*End of Lesson Plan - Version 1.0*
*Total Learning Time: Approximately 8-10 hours*
*Suitable for: Complete beginners with Windows computers*