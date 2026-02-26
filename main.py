from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from dotenv import load_dotenv
import os
import uuid
import json

from celery.result import AsyncResult
from celery_app import celery_app
from tasks import analyze_document_task

from database import engine, SessionLocal
from models import Base, AnalysisResult

# Create DB tables
Base.metadata.create_all(bind=engine)

# Load environment variables
load_dotenv()

app = FastAPI(title="Financial Document Analyzer")


@app.get("/")
async def root():
    return {"message": "Financial Document Analyzer API is running"}


@app.post("/analyze")
async def analyze_financial_document_endpoint(
    file: UploadFile = File(...),
    query: str = Form(
        default="Analyze this financial document for investment insights"
    ),
):

    file_id = str(uuid.uuid4())
    file_path = f"data/financial_document_{file_id}.pdf"

    try:
        os.makedirs("data", exist_ok=True)

        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)

        query = query.strip() if query else \
            "Analyze this financial document for investment insights"

        # Send to Celery
        task = analyze_document_task.delay(query, file_path)

        # Save to database
        db = SessionLocal()
        new_entry = AnalysisResult(
            task_id=task.id,
            file_name=file.filename,
            query=query,
            status="processing",
            result=""
        )
        db.add(new_entry)
        db.commit()
        db.close()

        return {
            "status": "processing",
            "task_id": task.id,
            "message": "Analysis started in background"
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error submitting financial document: {str(e)}",
        )


@app.get("/status/{task_id}")
def get_task_status(task_id: str):

    task = AsyncResult(task_id, app=celery_app)
    db = SessionLocal()

    record = db.query(AnalysisResult).filter(
        AnalysisResult.task_id == task_id
    ).first()

    if task.state == "PENDING":
        db.close()
        return {"status": "pending"}

    if task.state == "SUCCESS":
        try:
            structured_output = json.loads(str(task.result))
        except Exception:
            structured_output = {
                "error": "Model did not return valid JSON",
                "raw_output": str(task.result)
            }

        if record and record.status != "completed":
            record.status = "completed"
            record.result = json.dumps(structured_output)
            db.commit()

        db.close()

        return {
            "status": "completed",
            "analysis": structured_output
        }

    if task.state == "FAILURE":
        if record:
            record.status = "failed"
            record.result = str(task.result)
            db.commit()

        db.close()

        return {
            "status": "failed",
            "error": str(task.result)
        }

    db.close()
    return {"status": task.state}


@app.get("/history")
def get_history():

    db = SessionLocal()
    results = db.query(AnalysisResult).all()
    db.close()

    return results


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)