"""Restore a PostgreSQL custom-format backup; destructive and requires operator confirmation."""
import os,subprocess,sys
from pathlib import Path

def restore(source:str,confirm:bool=False):
    path=Path(source)
    if not path.is_file():raise FileNotFoundError(path)
    if not confirm:raise RuntimeError("Pass --confirm after verifying the target database and backup")
    url=os.environ.get("DATABASE_URL","")
    if not url.startswith("postgresql"):raise RuntimeError("DATABASE_URL must point to PostgreSQL")
    result=subprocess.run(["pg_restore","--clean","--if-exists","--no-owner","--dbname",url,str(path)],capture_output=True,text=True)
    if result.returncode:raise RuntimeError(result.stderr)
    return "restore completed"
if __name__=="__main__":
    if len(sys.argv)<3 or sys.argv[2]!="--confirm":raise SystemExit("Usage: restore_database.py BACKUP --confirm")
    print(restore(sys.argv[1],confirm=True))
