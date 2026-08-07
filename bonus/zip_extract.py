import zipfile as zip

def extract_archive(archive_path, dest_dir):
    with zip.ZipFile(archive_path, 'r') as zip_file:
        zip_file.extractall(dest_dir)

if(__name__ == "__main__"):
    extract_archive("compressed.zip", "dest")