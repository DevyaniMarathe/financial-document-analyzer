from celery_app import celery_app
from crew_runner import run_crew

@celery_app.task
def analyze_document_task(query, file_path):
    result = run_crew(query, file_path)
    return str(result)