# project: 05 file organizer

# import modules and global variables
from pathlib import Path
import shutil
base_directory = Path(r"H:\BUFFER\base")
target_directory = base_directory/"sorted"

# declare categories and extensions
## a dictionary data type 
FILE_CATEGORIES = {
    "images" : [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".svg", ".webp"],
    "documents": [".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx", ".ppt", ".pptx"],
    "videos": [".mp4", ".mkv", ".avi", ".mov", ".wmv", ".mpg", ".mpeg", ".xvid"],
    "audio": [".mp3", ".wav", ".aac", ".flac", ".ogg"],
    "archives": [".zip", ".rar", ".tar", ".gz", ".7z"] 
}


# create new directories based on categories
def create_directories():
    for category,_ in FILE_CATEGORIES.items():
        (target_directory/category).mkdir(parents=True,exist_ok=True)
    print("info: file category directories created")


# search and categorize files
def search_and_categorize_files(base_dir:Path):
    print("\n__directory file list__")
    for file in (base_dir.rglob("*")):
        print(file)
        if str(file).startswith(str(base_dir/"sorted")): # skip if file contains "base_dir/sorted" in it
            continue
        for category,extension in FILE_CATEGORIES.items():
            if file.suffix in extension:
                print(f"copy file {file} ==> {target_directory/category}")
                try:   
                    shutil.copy(file, target_directory/category)
                except shutil.SameFileError:
                    print(f"ops! duplicate files in {file}")
                    pass
    
    print(f"organizing files completed in the base directory {str(target_directory)}")


# run the application
def main():
    print(f"base directory is {base_directory}")
    print(f"target directory is {target_directory}")
    if target_directory.exists():
        if input(f"the target directory ({target_directory}) is already existed! \nAre you sure to continue? (y/n): ") == 'y':
            create_directories()
            search_and_categorize_files(base_directory)
        else:
            return
    create_directories()
    search_and_categorize_files(base_directory)
    return

main()
