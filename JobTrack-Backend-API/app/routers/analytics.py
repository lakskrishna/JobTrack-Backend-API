from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import datetime

from ..database import get_db
from ..models import JobApplication, Interview, User, ApplicationStatus
from ..schemas import DashboardAnalytics
from .auth import get_current_user

router = APIRouter(prefix="/analytics", tags=["Analytics & Dashboard"])

@router.get("/dashboard", response_model=DashboardAnalytics)
def get_dashboard_analytics(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    jobs_query = db.query(JobApplication).filter(JobApplication.user_id == current_user.id)
    
    total = jobs_query.count()
    wishlist = jobs_query.filter(JobApplication.status == ApplicationStatus.WISHLIST).count()
    applied = jobs_query.filter(JobApplication.status == ApplicationStatus.APPLIED).count()
    interviewing = jobs_query.filter(JobApplication.status == ApplicationStatus.INTERVIEWING).count()
    offer = jobs_query.filter(JobApplication.status == ApplicationStatus.OFFER).count()
    rejected = jobs_query.filter(JobApplication.status == ApplicationStatus.REJECTED).count()
    
    upcoming_interviews = db.query(Interview).join(JobApplication).filter(
        JobApplication.user_id == current_user.id,
        Interview.scheduled_at >= datetime.now(),
        Interview.is_completed == False
    ).count()
    
    return DashboardAnalytics(
        total_applications=total,
        wishlist_count=wishlist,
        applied_count=applied,
        interviewing_count=interviewing,
        offer_count=offer,
        rejected_count=rejected,
        upcoming_interviews_count=upcoming_interviews
    )