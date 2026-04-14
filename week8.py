
import os

# ---------------- Part A ----------------

main_folder = "lab_data"

# Create main folder
if not os.path.exists(main_folder):
    os.mkdir(main_folder)

# Create subfolders
subfolders = ["input", "output", "logs"]
for folder in subfolders:
    path = os.path.join(main_folder, folder)
    if not os.path.exists(path):
        os.mkdir(path)

# List contents
print("Contents of lab_data:")
for item in os.listdir(main_folder):
    item_path = os.path.join(main_folder, item)
    if os.path.isdir(item_path):
        print(item, "-> Directory")
    else:
        print(item, "-> File")

# Rename logs to history
old_name = os.path.join(main_folder, "logs")
new_name = os.path.join(main_folder, "history")

if os.path.exists(old_name):
    os.rename(old_name, new_name)

# ---------------- Part B ----------------

# Create notes.txt with 5 lines
notes_path = os.path.join(main_folder, "input", "notes.txt")

with open(notes_path, "w") as file:
    file.write("Line 1: Python is easy\n")
    file.write("Line 2: File handling\n")
    file.write("Line 3: OS module\n")
    file.write("Line 4: Practice makes perfect\n")
    file.write("Line 5: End of notes\n")

# Read file and count lines
with open(notes_path, "r") as file:
    lines = file.readlines()
    print("Number of lines:", len(lines))

# Copy content to summary.txt
summary_path = os.path.join(main_folder, "output", "summary.txt")

with open(notes_path, "r") as src, open(summary_path, "w") as dest:
    dest.write(src.read())

# ---------------- Part C ----------------

try:
    import pyfiglet

    ascii_text = pyfiglet.figlet_format("Retaj")
    ascii_path = os.path.join(main_folder, "output", "ascii.txt")

    with open(ascii_path, "w") as file:
        file.write(ascii_text)

    print("ASCII art created successfully")

except ImportError:
    print("pyfiglet is not installed. Please install it using: pip install pyfiglet")

# ---------------- Part D ----------------

history_path = os.path.join(main_folder, "history")

# Delete history folder if empty
if os.path.exists(history_path) and len(os.listdir(history_path)) == 0:
    os.rmdir(history_path)
    print("history folder deleted")
else:
    print("history folder not empty or does not exist")