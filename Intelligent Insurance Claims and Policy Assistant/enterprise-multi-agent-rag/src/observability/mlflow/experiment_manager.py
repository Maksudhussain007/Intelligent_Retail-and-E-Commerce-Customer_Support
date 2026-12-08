"""MLflow experiment tracking wrapper switchable by config."""

from src.core.settings import get_settings


def log_eval_to_mlflow(run_name: str, metrics: dict[str, float]) -> bool:
    s = get_settings()
    if not s.MLFLOW_TRACKING_URI:
        return False
    try:
        import mlflow

        mlflow.set_tracking_uri(s.MLFLOW_TRACKING_URI)
        with mlflow.start_run(run_name=run_name):
            mlflow.log_metrics(metrics)
        return True
    except Exception:
        return False
