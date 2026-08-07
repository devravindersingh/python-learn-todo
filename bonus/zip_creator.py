import zipfile as szip
import pathlib

def make_archive(filepaths, dest_dir):
    dest_dir = pathlib.Path(dest_dir, "compressed.zip")
    with szip.ZipFile(dest_dir, "w") as archive:
        for filepath in filepaths:
            print(filepath)
            filepath = pathlib.Path(filepath)
            print(filepath)
            archive.write(filepath, arcname=filepath.name)


if __name__ == "__main__":
    make_archive(filepaths=["bonus4.py", "bonus5.py"], dest_dir="dest")
