from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class Student(Base):
    __tablename__ = "student"

    # Ключевое изменение: primary_key=True И autoincrement=True
    user_id = Column(Integer, primary_key=True, autoincrement=True)

    level = Column(String, nullable=False)
    education_form = Column(String, nullable=False)
    subject_id = Column(Integer, nullable=False)
