# Smart File Organizer

## Overview

Smart File Organizer is a Python automation project that automatically sorts files into organised folders based on their file extensions.

The project demonstrates practical Python programming concepts, file handling, directory management, exception handling and automated testing.

## Features

- Automatically categorises files by extension.
- Creates destination folders for different file categories.
- Moves files into their respective folders.
- Prevents accidental overwriting of existing files.
- Handles missing files and invalid directories.
- Supports unknown file extensions through an Others category.

## File Categories

| Category | Supported Extensions |
|---|---|
| Documents | .pdf, .docx, .txt |
| Images | .jpg, .jpeg, .png |
| Spreadsheets | .xlsx, .csv |
| Videos | .mp4, .mkv |
| Audio | .mp3, .wav |
| Others | All other extensions |

## Technologies Used

- Python 3.12
- pathlib
- shutil
- pytest

## Project Structure

```text
smart-file-organizer/
│
├── file_organizer.py
├── test_organizer.py
├── sample_files/
└── README.md
```

## How to Run

1. Clone the repository.
2. Activate your Python virtual environment.
3. Run the organiser:

```bash
python file_organizer.py
```

Update the source and destination paths in the main execution block to match your folders.

## Running Tests

Install pytest if necessary:

```bash
pip install pytest
```

Run the tests:

```bash
pytest -v
```

**Testing result:** 9 tests passed.

## Key Learning Outcomes

- Python functions and function reuse.
- Working with pathlib and filesystem paths.
- Creating nested directories.
- Moving files using shutil.
- Exception handling.
- Preventing duplicate files.
- Writing automated tests with pytest.

## Future Improvements

- Add a graphical user interface.
- Support more file extensions.
- Generate organisation reports.
- Add logging.
- Support recursive folder organisation.

## Author

Esther Wanjiru Maina

GitHub: https://github.com/mainaesther302
