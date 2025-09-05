from fastapi import APIRouter
from app.tasks import scheduler, last_run_time, retry_all_glpi
import asyncio

router = APIRouter()

@router.get("/status")
def scheduler_status():
    if scheduler is None:
        return {"status": "desativado"}

    job = scheduler.get_job("retry_glpi")
    if not job:
        return {"status": "sem jobs ativos"}

    return {
        "status": "ativo",
        "ultima_execucao": str(last_run_time) if last_run_time else None,
        "proxima_execucao": str(job.next_run_time) if job.next_run_time else None,
        "intervalo_minutos": job.trigger.interval.total_seconds() / 60
    }

@router.post("/run-now")
async def run_now():
    """
    Executa o job retry_all_glpi imediatamente, sem esperar o agendamento.
    """
    await retry_all_glpi()
    return {"status": "executado", "ultima_execucao": str(last_run_time)}
