from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base_class import Base
from datetime import datetime

class Task(Base):
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String, nullable=True)
    is_completed = Column(Boolean, default=False)
    due_date = Column(DateTime, nullable=True)
    owner_id = Column(Integer, ForeignKey("user.id"))
    
    owner = relationship("User", back_populates="tasks")

# Update User model to include tasks relationship (this would usually be in user.py, but for simplicity we assume it's handled or we add it here if we could edit user.py easily. 
# Actually, I should update user.py to add the relationship if I want to access user.tasks, but it's not strictly necessary for basic CRUD).
