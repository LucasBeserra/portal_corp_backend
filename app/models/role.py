from sqlalchemy import Column, Integer, String, ForeignKey
from app.database.connection import Base

class Role(Base):
    __tablename__ = "roles"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    application_id = Column(Integer, ForeignKey("applications.id"))