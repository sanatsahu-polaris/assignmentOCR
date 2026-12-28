from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import uuid

from app.database import get_db
from app.models import domain
from pydantic import BaseModel

router = APIRouter()

# --- Pydantic Schemas ---
class AssignmentCreate(BaseModel):
    course_id: str
    title: str
    subject: str

class AssignmentResponse(AssignmentCreate):
    id: str
    status: str
    version: int

    class Config:
        from_attributes = True


# --- Endpoints ---
@router.post("/assignments", response_model=AssignmentResponse)
def create_assignment(assignment: AssignmentCreate, db: Session = Depends(get_db)):
    db_assignment = domain.Assignment(
        id=str(uuid.uuid4()),
        course_id=assignment.course_id,
        title=assignment.title,
        subject=assignment.subject
    )
    db.add(db_assignment)
    db.commit()
    db.refresh(db_assignment)
    return db_assignment

@router.get("/assignments", response_model=List[AssignmentResponse])
def get_assignments(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    assignments = db.query(domain.Assignment).offset(skip).limit(limit).all()
    return assignments

@router.post("/submissions")
def create_submission(assignment_id: str, student_id: str, file_uri: str, db: Session = Depends(get_db)):
    db_submission = domain.Submission(
        id=str(uuid.uuid4()),
        student_id=student_id,
        assignment_id=assignment_id,
        file_uri=file_uri
    )
    db.add(db_submission)
    db.commit()
    db.refresh(db_submission)
    return db_submission

@router.post("/submissions/{submission_id}/evaluate")
def trigger_evaluation(submission_id: str, db: Session = Depends(get_db)):
    submission = db.query(domain.Submission).filter(domain.Submission.id == submission_id).first()
    if not submission:
        raise HTTPException(status_code=404, detail="Submission not found")
    
    # We should get the assignment and questions here. For MVP, we simulate a question type.
    # In a real scenario, this would loop through questions and run the workflow for each.
    
    from app.agents.orchestrator import evaluation_app
    
    initial_state = {
        "submission_id": submission_id,
        "question_type": "MATH", # Hardcoded for demonstration
        "student_answer_text": "",
        "expected_answer_text": "x = 5",
        "max_marks": 10,
        "rubric": {"criteria": ["correct formula", "correct answer"]},
        "suggested_marks": 0,
        "confidence_score": 0.0,
        "flags": [],
        "status": "EVALUATING",
        "feedback": ""
    }
    
    # Run the agent workflow synchronously for MVP
    result = evaluation_app.invoke(initial_state)
    
    submission.status = domain.SubmissionStatus.EVALUATING if result["status"] != "APPROVED" else domain.SubmissionStatus.APPROVED
    db.commit()
    
    return {"status": "Evaluation triggered", "submission_id": submission_id, "result": result}
