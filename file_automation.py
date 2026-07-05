import os
import shutil

# ---------- 1. WRITE TO A TXT FILE ----------
def write_txt_file(filename, content):
    """Writes given content to a text file. Creates the file if it doesn't exist."""
    try:
        with open(filename, "w") as f:
            f.write(content)
        print(f"[OK] Written to {filename}")
    except Exception as e:
        print(f"[ERROR] Could not write to {filename}: {e}")


# ---------- 2. READ FROM A TXT FILE ----------
def read_txt_file(filename):
    """Reads and prints content of a text file. Handles missing file error."""
    try:
        with open(filename, "r") as f:
            content = f.read()
        print(f"[OK] Content of {filename}:\n{content}")
    except FileNotFoundError:
        print(f"[ERROR] {filename} not found.")
    except Exception as e:
        print(f"[ERROR] {e}")


# ---------- 3. WRITE TO A CSV FILE ----------
def write_csv_file(filename, rows):
    """Writes a list of rows (each row is a list) into a CSV file."""
    import csv
    try:
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(rows)
        print(f"[OK] CSV written to {filename}")
    except Exception as e:
        print(f"[ERROR] Could not write CSV: {e}")


# ---------- 4. READ CSV FILE ----------
def read_csv_file(filename):
    """Reads and prints each row of a CSV file."""
    import csv
    try:
        with open(filename, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                print(row)
    except FileNotFoundError:
        print(f"[ERROR] {filename} not found.")
    except Exception as e:
        print(f"[ERROR] {e}")


# ---------- 5. RENAME A FILE ----------
def rename_file(old_name, new_name):
    """Renames a file. Handles case where source file doesn't exist."""
    try:
        os.rename(old_name, new_name)
        print(f"[OK] Renamed {old_name} -> {new_name}")
    except FileNotFoundError:
        print(f"[ERROR] {old_name} not found, cannot rename.")
    except Exception as e:
        print(f"[ERROR] {e}")


# ---------- 6. MOVE A FILE ----------
def move_file(filename, destination_folder):
    """Moves a file into a destination folder. Creates the folder if missing."""
    try:
        if not os.path.exists(destination_folder):
            os.makedirs(destination_folder)  # create folder if it doesn't exist
        shutil.move(filename, os.path.join(destination_folder, filename))
        print(f"[OK] Moved {filename} to {destination_folder}/")
    except FileNotFoundError:
        print(f"[ERROR] {filename} not found, cannot move.")
    except Exception as e:
        print(f"[ERROR] {e}")


# ---------- 7. DELETE A FILE ----------
def delete_file(filename):
    """Deletes a file safely, handling the case where it doesn't exist."""
    try:
        os.remove(filename)
        print(f"[OK] Deleted {filename}")
    except FileNotFoundError:
        print(f"[ERROR] {filename} not found, cannot delete.")
    except Exception as e:
        print(f"[ERROR] {e}")


# ---------- DEMO / MAIN AUTOMATION FLOW ----------
if __name__ == "__main__":
    # Step 1: Create and write a txt file
    write_txt_file("notes.txt", "This is a sample automation test file.\nSecond line here.")

    # Step 2: Read it back
    read_txt_file("notes.txt")

    # Step 3: Create and write a csv file
    sample_data = [
        ["Name", "Marks"],
        ["Eshwar", "90"],
        ["Rahul", "85"]
    ]
    write_csv_file("data.csv", sample_data)

    # Step 4: Read the csv file
    read_csv_file("data.csv")

    # Step 5: Rename the txt file
    rename_file("notes.txt", "notes_renamed.txt")

    # Step 6: Move the renamed file into a new folder
    move_file("notes_renamed.txt", "archive")

    # Step 7: Try deleting a file that doesn't exist (to show error handling)
    delete_file("nonexistent_file.txt")

    # Step 8: Delete the csv file for real
    delete_file("data.csv")