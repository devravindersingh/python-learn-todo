#create zip files
import shutil
from pathlib import Path
FILEPATH = Path(__file__).resolve().parent.parent/"extra_files"
shutil.make_archive(str(FILEPATH) + "/output", "zip", FILEPATH)
