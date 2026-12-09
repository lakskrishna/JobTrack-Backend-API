from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime
from typing import List

from ..database import get_db
from ..models import Interview, JobApplication, User
from ..schemas import InterviewCreate, InterviewOut
from .auth import get_current_user

router = APIRouter(prefix="/interviews", tags=["Interviews"])

@router.post("/", response_model=InterviewOut, status_code=status.HTTP_201_CREATED)
def schedule_interview(
    interview_in: InterviewCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Ensure job belongs to the current user
    job = db.query(JobApplication).filter(
        JobApplication.id == interview_in.job_id,
        JobApplication.user_id == current_user.id
    ).first()
    if not job:
        raise HTTPException(status_code=404, detail="Associated Job application not found")
    
    new_interview = Interview(**interview_in.model_dump())
    
    # Auto update status to 'Interviewing' if not already
    if job.status != "Interviewing":
        job.status = "Interviewing"
        
    db.add(new_interview)
    db.commit()
    db.refresh(new_interview)
    return new_interview

@router.get("/", response_model=List[InterviewOut])
def list_interviews(
    upcoming_only: bool = False,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    query = db.query(Interview).join(JobApplication).filter(
        JobApplication.user_id == current_user.id
    )
    if upcoming_only:
        query = query.filter(Interview.scheduled_at >= datetime.now(), Interview.is_completed == False)
    return query.order_by(Interview.scheduled_at.asc()).all()

@router.patch("/{interview_id}/complete", response_model=InterviewOut)
def complete_interview(
    interview_id: int,
    feedback: str = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    interview = db.query(Interview).join(JobApplication).filter(
        Interview.id == interview_id,
        JobApplication.user_id == current_user.id
    ).first()
    if not interview:
        raise HTTPException(status_code=404, detail="Interview not found")
    
    interview.is_completed = True
    if feedback:
        interview.feedback_notes = feedback
    db.commit()
    db.refresh(interview)
    return interview