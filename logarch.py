import pathlib
import tarfile
import time
import shutil

SOURCEDIR = "./testing"        
BACKUPDIR = "./logs"
DAYSTHRESHOLD = 7
MAXSECONDS = 180
ARCHIVENAME = f"archive_{time.time()}.tar.gz"

def cleanupandarchive():
    source_path = pathlib.Path(SOURCEDIR)
    backup_path = pathlib.Path(BACKUPDIR)

    backup_path.mkdir(exist_ok=True)

    current_time = time.time()
    filestoarchive = []

    for file in source_path.iterdir():
        if file.is_file():
            fileageseconds = current_time - file.stat().st_mtime
            if fileageseconds > MAXSECONDS:
                filestoarchive.append(file)

    if not filestoarchive:
        print("No files found to archive.")
        return

    archivefullpath = backup_path / ARCHIVENAME
    
    print(f"Archiving {len(filestoarchive)} files...")
    with tarfile.open(archivefullpath, "w:gz") as tar:
        for file in filestoarchive:
            tar.add(file, arcname=file.name)
            
    for file in filestoarchive:
        file.unlink(SOURCEDIR)
        
    print(f"Archive created at: {archivefullpath}")

if __name__ == "__main__":
    cleanupandarchive()
