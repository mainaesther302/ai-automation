
import pytest

from file_organizer import (
    get_file_category,
    create_destination_folders,
    move_file,
    organize_files
)


# TEST 1: File categorisation
def test_file_categories():
    assert get_file_category("report.pdf") == "Documents"
    assert get_file_category("photo.jpg") == "Images"
    assert get_file_category("budget.xlsx") == "Spreadsheets"
    assert get_file_category("song.mp3") == "Audio"
    assert get_file_category("movie.mp4") == "Videos"
    assert get_file_category("unknown.xyz") == "Others"
    assert get_file_category("REPORT.PDF") == "Documents"


# TEST 2: Create destination folders
def test_create_destination_folders(tmp_path):
    destination = tmp_path / "Organised"

    create_destination_folders(destination)

    assert (destination / "Documents").is_dir()
    assert (destination / "Images").is_dir()
    assert (destination / "Spreadsheets").is_dir()
    assert (destination / "Videos").is_dir()
    assert (destination / "Audio").is_dir()
    assert (destination / "Others").is_dir()


# TEST 3: Move a file successfully
def test_move_file(tmp_path):
    source = tmp_path / "report.pdf"
    destination = tmp_path / "Documents"

    source.write_text("Test document")

    moved_file = move_file(source, destination)

    assert moved_file.exists()
    assert not source.exists()
    assert moved_file.read_text() == "Test document"


# TEST 4: Prevent duplicate files
def test_prevent_duplicate_files(tmp_path):
    source = tmp_path / "report.pdf"
    destination = tmp_path / "Documents"

    source.write_text("New document")
    destination.mkdir()

    existing_file = destination / "report.pdf"
    existing_file.write_text("Existing document")

    with pytest.raises(FileExistsError):
        move_file(source, destination)

    assert source.exists()
    assert existing_file.read_text() == "Existing document"


# TEST 5: Handle missing source files
def test_missing_source_file(tmp_path):
    source = tmp_path / "missing.pdf"
    destination = tmp_path / "Documents"

    with pytest.raises(FileNotFoundError):
        move_file(source, destination)


# TEST 6: Organise multiple files
def test_organize_files(tmp_path):
    source = tmp_path / "Downloads"
    destination = tmp_path / "Organised"

    source.mkdir()

    (source / "report.pdf").write_text("Document")
    (source / "photo.jpg").write_text("Image")
    (source / "budget.xlsx").write_text("Spreadsheet")
    (source / "unknown.xyz").write_text("Unknown file")

    organize_files(source, destination)

    assert (destination / "Documents" / "report.pdf").exists()
    assert (destination / "Images" / "photo.jpg").exists()
    assert (destination / "Spreadsheets" / "budget.xlsx").exists()
    assert (destination / "Others" / "unknown.xyz").exists()

    assert not (source / "report.pdf").exists()
    assert not (source / "photo.jpg").exists()


# TEST 7: Reject a missing source folder
def test_missing_source_folder(tmp_path):
    source = tmp_path / "Missing"
    destination = tmp_path / "Organised"

    with pytest.raises(FileNotFoundError):
        organize_files(source, destination)


# TEST 8: Reject the same source and destination
def test_same_source_and_destination(tmp_path):
    folder = tmp_path / "Downloads"
    folder.mkdir()

    with pytest.raises(ValueError):
        organize_files(folder, folder)


# TEST 9: Prevent duplicates during complete organisation
def test_organize_files_with_duplicate(tmp_path):
    source = tmp_path / "Downloads"
    destination = tmp_path / "Organised"

    source.mkdir()

    # Create a source file
    source_file = source / "report.pdf"
    source_file.write_text("New document")

    # Create an existing destination file
    existing_folder = destination / "Documents"
    existing_folder.mkdir(parents=True)

    existing_file = existing_folder / "report.pdf"
    existing_file.write_text("Existing document")

    # Run the organiser
    organize_files(source, destination)

    # Verify existing file was not overwritten
    assert existing_file.read_text() == "Existing document"

    # Verify source file was not deleted
    assert source_file.exists()

    # Verify source content remains unchanged
    assert source_file.read_text() == "New document"
