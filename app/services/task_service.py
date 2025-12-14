from sqlalchemy.orm import Session
from app.models.task import Task

def get_tasks_for_user(db: Session, user_id: int):
    return db.query(Task).filter(Task.user_id == user_id).all()

def get_all_tasks(db: Session):
    return db.query(Task).all()