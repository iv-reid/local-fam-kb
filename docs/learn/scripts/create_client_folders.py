"""
Client Folder Structure Creator
This script creates organized folder structures for multiple clients
without using any personal information
"""

import os
from datetime import datetime

def create_client_folders(num_clients=7):
    """
    Creates folder structure for specified number of clients
    Each client gets organized subfolders for different document types
    """

    # Base directory for all client folders
    base_path = "ClientFolders"
    timestamp = datetime.now().strftime("%Y%m%d")

    # Create base directory if it doesn't exist
    if not os.path.exists(base_path):
        os.makedirs(base_path)
        print(f"✓ Created main directory: {base_path}")
    else:
        print(f"→ Using existing directory: {base_path}")

    # Define the subfolder structure each client needs
    subfolders = [
        "Documents",
        "Documents/Contracts",
        "Documents/Proposals",
        "Invoices",
        "Invoices/Paid",
        "Invoices/Pending",
        "Communications",
        "Communications/Emails",
        "Communications/Meeting_Notes",
        "Projects",
        "Projects/Active",
        "Projects/Completed",
        "Reports"
    ]

    # Track creation statistics
    folders_created = 0
    folders_existing = 0

    print(f"\nCreating folders for {num_clients} clients...")
    print("-" * 40)

    # Create folder structure for each client
    for i in range(1, num_clients + 1):
        client_name = f"Client{i:03d}"  # Format as Client001, Client002, etc.
        client_path = os.path.join(base_path, client_name)

        # Create main client folder
        if not os.path.exists(client_path):
            os.makedirs(client_path)
            print(f"\n✓ Created client folder: {client_name}")
            folders_created += 1
        else:
            print(f"\n→ Client folder exists: {client_name}")
            folders_existing += 1

        # Create subfolders for this client
        for subfolder in subfolders:
            subfolder_path = os.path.join(client_path, subfolder)
            if not os.path.exists(subfolder_path):
                os.makedirs(subfolder_path)
                folders_created += 1
                print(f"  + {subfolder}")
            else:
                folders_existing += 1

        # Create a README file for each client
        readme_path = os.path.join(client_path, "README.txt")
        if not os.path.exists(readme_path):
            with open(readme_path, 'w') as f:
                f.write(f"Client Folder: {client_name}\n")
                f.write(f"Created: {datetime.now().strftime('%B %d, %Y')}\n")
                f.write("-" * 40 + "\n\n")
                f.write("Folder Structure:\n")
                f.write("• Documents/ - Contracts, proposals, and agreements\n")
                f.write("• Invoices/ - Billing and payment records\n")
                f.write("• Communications/ - Email and meeting records\n")
                f.write("• Projects/ - Active and completed project files\n")
                f.write("• Reports/ - Analytics and progress reports\n")
                f.write("\n")
                f.write("Note: Keep all sensitive information encrypted\n")
                f.write("and follow data protection guidelines.\n")

    # Print summary
    print("\n" + "=" * 40)
    print("FOLDER CREATION COMPLETE")
    print("=" * 40)
    print(f"Total folders created: {folders_created}")
    print(f"Existing folders found: {folders_existing}")
    print(f"Client folders: {num_clients}")
    print(f"Location: {os.path.abspath(base_path)}")

    return base_path

def create_folder_index(base_path):
    """
    Creates an index file listing all client folders
    """
    index_file = os.path.join(base_path, "CLIENT_INDEX.txt")

    with open(index_file, 'w') as f:
        f.write("CLIENT FOLDER INDEX\n")
        f.write("=" * 40 + "\n")
        f.write(f"Generated: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}\n\n")

        # List all client folders
        clients = [d for d in os.listdir(base_path)
                  if os.path.isdir(os.path.join(base_path, d)) and d.startswith("Client")]

        f.write(f"Total Clients: {len(clients)}\n\n")

        for client in sorted(clients):
            client_path = os.path.join(base_path, client)

            # Count files in each client folder
            total_files = sum([len(files) for r, d, files in os.walk(client_path)])

            f.write(f"{client}:\n")
            f.write(f"  Location: {client_path}\n")
            f.write(f"  Files: {total_files}\n")
            f.write(f"  Status: Active\n")
            f.write("\n")

    print(f"\n✓ Index created: {index_file}")

if __name__ == "__main__":
    print("CLIENT FOLDER STRUCTURE CREATOR")
    print("=" * 40)

    # Ask user for number of clients
    try:
        response = input("\nHow many client folders do you need? (default: 7): ")
        if response.strip():
            num_clients = int(response)
        else:
            num_clients = 7

        if num_clients < 1 or num_clients > 100:
            print("Please enter a number between 1 and 100")
            exit()

        # Create the folders
        base_path = create_client_folders(num_clients)

        # Create an index file
        create_folder_index(base_path)

        print("\n✅ All tasks completed successfully!")
        print(f"\nYou can find your client folders at:")
        print(f"→ {os.path.abspath(base_path)}")

    except ValueError:
        print("Error: Please enter a valid number")
    except Exception as e:
        print(f"An error occurred: {e}")