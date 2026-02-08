from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.db.session import Base


class Personnel(Base):
    __tablename__ = "Personnel"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    username = Column(String(100), unique=True, nullable=False, index=True)
    password = Column(String(255), nullable=False, comment="Hashed password using bcrypt")
    full_name = Column(String(200), nullable=False)
    email = Column(String(150), unique=True, nullable=True, index=True)
    phone = Column(String(20), nullable=True)
    role_type = Column(Integer, ForeignKey("Roles.id", ondelete="RESTRICT", onupdate="CASCADE"), nullable=False, index=True)
    is_active = Column(Boolean, default=True, nullable=False, index=True)
    last_login = Column(DateTime, nullable=True)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)
    
    # Relationship with Role
    role = relationship("Role", back_populates="personnel")
    
    def __repr__(self):
        return f"<Personnel(id={self.id}, username='{self.username}', role_type={self.role_type})>"