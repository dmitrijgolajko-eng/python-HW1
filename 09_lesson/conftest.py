import pytest
from sqlalchemy import text
from config import SessionLocal
from models import Student

@pytest.fixture
def test_student():
    """Создаёт тестового студента и возвращает его ID."""
    session = SessionLocal()
    try:
        student = Student(
            name="Test Student Auto",
            email="test.auto@example.com",
            is_active=True
        )
        session.add(student)
        session.commit()
        yield student.id
    finally:
        # Очистка: удаляем только этого студента
        try:
            session.execute(
                text("DELETE FROM student WHERE id = :id"),
                {"id": student.id}
            )
            session.commit()
        except Exception:
            session.rollback()
        session.close()
