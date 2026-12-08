"""Create a PostgreSQL custom-format backup using pg_dump."""
import os,subprocess,sys
from pathlib import Path
from urllib.parse import urlparse

def backup(output:str="storage/backups/lexicore.dump"):
    url=os.environ.get("DATABASE_URL","")
    if not url.startswith("postgresql"):
        raise RuntimeError("DATABASE_URL must point to PostgreSQL")
    target=Path(output);target.parent.mkdir(parents=True,exist_ok=True)
    result=subprocess.run(["pg_dump","--format=custom","--no-owner","--file",str(target),url],capture_output=True,text=True)
    if result.returncode:raise RuntimeError(result.stderr)
    return str(target)
if __name__=="__main__":print(backup(sys.argv[1] if len(sys.argv)>1 else "storage/backups/lexicore.dump"))
