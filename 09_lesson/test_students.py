import pytest
from sqlalchemy import text
from config import SessionLocal


@pytest.fixture
def setup_subject():
    """Фикстура для подготовки зависимости subject"""
    session = SessionLocal()
    subject_id = None
    try:
        result = session.execute(text(
            "SELECT subject_id FROM subject LIMIT 1"))
        row = result.fetchone()

        if row:
            subject_id = row[0]
        else:
            res = session.execute(
                text("INSERT INTO subject ("
                     "name) VALUES (:name) RETURNING subject_id"),
                {"name": "Test Subject"}
            )
            session.commit()
            subject_id = res.scalar()

        yield subject_id
    except Exception as e:
        session.rollback()
        raise e
    finally:
        session.close()


def test_create_student(setup_subject):
    """Тест на создание студента"""
    session = SessionLocal()
    subject_id = setup_subject
    student_id = None

    try:
        result = session.execute(
            text("""
                INSERT INTO student (level, education_form, subject_id)
                VALUES (:level, :education_form, :subject_id)
                RETURNING user_id
            """),
            {
                "level": "Pre-Intermediate",
                "education_form": "group",
                "subject_id": subject_id
            }
        )
        session.commit()

        student_id = result.scalar()
        assert student_id is not None

        check = session.execute(
            text("SELECT * FROM student WHERE user_id = :id"),
            {"id": student_id}
        )
        assert check.fetchone() is not None

    except Exception as e:
        session.rollback()
        raise e
    finally:
        session.close()


def test_update_student(setup_subject):
    """Тест на обновление студента"""
    session = SessionLocal()
    subject_id = setup_subject
    student_id = None

    try:
        # 1. Создаем студента
        create_res = session.execute(
            text("""
                INSERT INTO student (level, education_form, subject_id)
                VALUES (:level, :education_form, :subject_id)
                RETURNING user_id
            """),
            {
                "level": "Beginner",
                "education_form": "group",
                "subject_id": subject_id
            }
        )
        session.commit()
        student_id = create_res.scalar()
        assert student_id is not None, "Не удалось получить ID созданного студента"

        # 2. Обновляем данные (исправленная логика)
        new_level = "Intermediate"
        new_form = "individual"

        session.execute(
            text("""
                UPDATE student 
                SET level = :new_level, education_form = :new_form 
                WHERE user_id = :id
            """),
            {
                "new_level": new_level,
                "new_form": new_form,
                "id": student_id
            }
        )
        session.commit()

        # 3. Проверяем, что данные действительно обновились
        check = session.execute(
            text(
                "SELECT level, education_form "
                "FROM student WHERE user_id = :id"
            ),
            {"id": student_id}
        )
        row = check.mappings().first()

        assert row is not None, \
            "Студент не найден после обновления"
        assert row["level"] == new_level, \
            f"Уровень не обновился: ожидалось {new_level}, получено {row['level']}"
        assert row["education_form"] == new_form, \
            f"Форма обучения не обновилась: ожидалось {new_form}, получено {row['education_form']}"

    except Exception as e:
        session.rollback()
        raise e
    finally:
        # Опционально: очистка данных после теста
        if student_id is not None:
            try:
                session.execute(
                    text("DELETE FROM student WHERE user_id = :id"),
                    {"id": student_id}
                )
                session.commit()
            except Exception:
                session.rollback()

def test_delete_student(setup_subject):
    """Тест на удаление студента"""
    session = SessionLocal()
    subject_id = setup_subject
    student_id = None

    try:
        # Создаем студента для удаления
        create_res = session.execute(
            text("""
                INSERT INTO student (level, education_form, subject_id)
                VALUES (:level, :education_form, :subject_id)
                RETURNING user_id
            """),
            {
                "level": "Advanced",
                "education_form": "group",
                "subject_id": subject_id
            }
        )
        session.commit()
        student_id = create_res.scalar()

        # Проверяем существование записи перед удалением
        check_before = session.execute(
            text("SELECT * FROM student WHERE user_id = :id"),
            {"id": student_id}
        )
        assert check_before.fetchone() is not None, \
            "Студент не найден перед удалением"

        # Выполняем удаление
        session.execute(
            text("DELETE FROM student WHERE user_id = :id"),
            {"id": student_id}
        )
        session.commit()

        # Проверяем отсутствие записи после удаления
        check_after = session.execute(
            text("SELECT * FROM student WHERE user_id = :id"),
            {"id": student_id}
        )
        assert check_after.fetchone() is None, "Студент не был удален из базы"

    except Exception as e:
        session.rollback()
        raise e
    finally:
        session.close()
