"""Evaluation endpoints."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.api.dependencies import CurrentUser, get_current_user, require_perm
from src.api.schemas.evaluation_schema import EvaluationRunRequest
from src.database.repositories.evaluation_repository import EvaluationRepository
from src.database.session import get_db
from src.services.document_service import EvaluationService

router = APIRouter(prefix="/evaluation", tags=["evaluation"])


@router.post("/run")
def run_evaluation(
    body: EvaluationRunRequest,
    user: CurrentUser = Depends(require_perm("evaluation:run")),
    db: Session = Depends(get_db),
):
    from src.evaluation.evaluation_pipeline import EvaluationPipeline

    report = EvaluationPipeline().run(dataset_path=body.dataset_path)
    rec = EvaluationRepository(db).create_evaluation(
        tenant_id=user.tenant_id,
        run_name=report["run_name"],
        dataset_name=report["dataset_name"],
        total_samples=report["total_samples"],
        precision_at_k=report["metrics"].get("precision_at_k"),
        recall_at_k=report["metrics"].get("recall_at_k"),
        faithfulness=report["metrics"].get("faithfulness"),
        answer_relevance=report["metrics"].get("answer_relevance"),
        citation_accuracy=report["metrics"].get("citation_accuracy"),
        hallucination_rate=report["metrics"].get("hallucination_rate"),
        coverage_verdict_accuracy=report["metrics"].get("coverage_verdict_accuracy"),
        exclusion_recall=report["metrics"].get("exclusion_recall"),
        abstention_rate=report["metrics"].get("abstention_rate"),
        metrics_json=report["metrics"],
        report_path=report.get("report_path"),
    )
    return {"id": rec.id, **report}


@router.get("/reports")
def list_reports(user: CurrentUser = Depends(get_current_user), db: Session = Depends(get_db)):
    reports = EvaluationService().list_reports(db, tenant_id=user.tenant_id)
    return [
        {
            "id": r.id,
            "run_name": r.run_name,
            "dataset_name": r.dataset_name,
            "total_samples": r.total_samples,
            "metrics": r.metrics_json,
            "created_at": r.created_at,
        }
        for r in reports
    ]
