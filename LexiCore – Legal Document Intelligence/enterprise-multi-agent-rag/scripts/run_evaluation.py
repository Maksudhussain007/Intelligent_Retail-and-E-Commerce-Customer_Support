"""Run the deterministic local test/evaluation suite."""
import subprocess,sys
if __name__=="__main__":
    raise SystemExit(subprocess.call([sys.executable,"-m","pytest","-q","tests/unit","tests/security","tests/evaluation"]))
