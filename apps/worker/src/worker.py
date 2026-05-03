# apps/worker/src/worker.py

import time
from typing import Dict, Any

from apps.worker.src.queue import queue
from apps.worker.src.jobs.embedding_job import run_embedding_job
from apps.worker.src.jobs.ingestion_job import run_ingestion_job

from packages.observability.logger import get_logger
from packages.config.constants import JOB_TYPE_EMBEDDING, JOB_TYPE_INGESTION

_logger = get_logger("worker")


class Worker:
    """
    Background worker that processes jobs from queue.
    """

    def __init__(self) -> None:
        self.running = True

    def handle_job(self, job: Dict[str, Any]) -> None:
        job_type = job.get("type")
        payload = job.get("payload", {})

        try:
            if job_type == JOB_TYPE_EMBEDDING:
                result = run_embedding_job(payload)

            elif job_type == JOB_TYPE_INGESTION:
                result = run_ingestion_job(payload)

            else:
                _logger.warning(f"Unknown job type: {job_type}")
                return

            _logger.info(f"Job completed: {result}")

        except Exception as e:
            _logger.error(f"Job failed: {e}")

    def run(self) -> None:
        _logger.info("Worker started")

        while self.running:
            job = queue.dequeue(timeout=5)

            if not job:
                time.sleep(1)
                continue

            self.handle_job(job)


if __name__ == "__main__":
    worker = Worker()
    worker.run()