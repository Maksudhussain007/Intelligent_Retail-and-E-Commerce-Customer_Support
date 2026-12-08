"""Background evaluation task delegates to the deterministic test suite."""
import subprocess,sys
try:
    from src.workers.celery_app import celery_app
except ImportError: celery_app=None

def run_evaluation()->dict:
    result=subprocess.run([sys.executable,"-m","pytest","-q","tests/evaluation"],capture_output=True,text=True)
    return {"returncode":result.returncode,"stdout":result.stdout[-8000:],"stderr":result.stderr[-4000:]}
if celery_app:
    @celery_app.task(name="lexicore.run_evaluation")
    def run_evaluation_task():return run_evaluation()
