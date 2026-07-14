import glob
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
FILE_DIR = BASE_DIR.parent/"extra_files"

myfiles = glob.glob(str(FILE_DIR)+"/*.txt")

for file in myfiles:
    with open(file, "r") as f:
        print("Content of file :", f.name)
        print(f.read().upper())