
from pathlib import Path
import shutil


FILE_CATEGORIES = {
    "Documents": [".pdf", ".docx", ".txt"],
    "Images": [".jpg", ".jpeg", ".png"],
    "Spreadsheets": [".xlsx", ".csv"],
    "Videos": [".mp4", ".mkv"],
    "Audio": [".mp3", ".wav"]
}


# 1. Identify the file category
def get_file_category(file_path: str | Path) -> str:
    file_path = Path(file_path)

    for category, extensions in FILE_CATEGORIES.items():
        if file_path.suffix.lower() in extensions:
            return category

    return "Others"


# 2. Create destination folders
def create_destination_folders(base_folder: str | Path) -> None:
    base_folder = Path(base_folder)

    for category in FILE_CATEGORIES.keys():
        (base_folder / category).mkdir(
            parents=True,
            exist_ok=True
        )

    (base_folder / "Others").mkdir(
        parents=True,
        exist_ok=True
    )


# 3. Move files and prevent duplicates
def move_file(file_path: str | Path, destination: str | Path) -> Path:
    file_path = Path(file_path)
    destination = Path(destination)

    if not file_path.is_file():
        raise FileNotFoundError(
            f"Source file does not exist: {file_path}"
        )

    destination.mkdir(parents=True, exist_ok=True)

    destination_file = destination / file_path.name

    if destination_file.exists():
        raise FileExistsError(
            f"File already exists: {destination_file}"
        )

    try:
        shutil.move(str(file_path), str(destination_file))
        print(f"Moved {file_path.name} successfully.")
        return destination_file

    except OSError as error:
        print(f"File movement failed: {error}")
        raise


# 4. Organize files automatically
def organize_files(
    source_folder: str | Path,
    destination_folder: str | Path
) -> None:

    source_folder = Path(source_folder)
    destination_folder = Path(destination_folder)

    if not source_folder.exists():
        raise FileNotFoundError(
            f"The folder '{source_folder}' does not exist."
        )

    if not source_folder.is_dir():
        raise NotADirectoryError(
            f"The path '{source_folder}' is not a directory."
        )

    if source_folder.resolve() == destination_folder.resolve():
        raise ValueError(
            "Source and destination folders cannot be the same."
        )

    print("Organizing files in:", source_folder.resolve())

    # Create category folders inside destination
    create_destination_folders(destination_folder)

    # Loop through files in source folder
    for file_path in source_folder.iterdir():

        # Skip directories
        if not file_path.is_file():
            continue

        # Identify file category
        category = get_file_category(file_path)

        # Find the appropriate destination folder
        category_folder = destination_folder / category

        try:
            move_file(file_path, category_folder)

        except (FileExistsError, FileNotFoundError, OSError) as error:
            print(f"Could not move {file_path.name}: {error}")
            continue

    print("File organization completed.")


# 5. Run the program
if __name__ == "__main__":

    source = Path("Downloads")
    destination = Path("Organised")

    organize_files(source, destination)
