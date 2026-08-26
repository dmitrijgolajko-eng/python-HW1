import os
import uuid
import requests
import pytest
import load_dotenv

# Путь к корню проекта (на уровень выше от текущей папки conftest.py)
root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
load_dotenv(os.path.join(root_dir, '.env'))

BASE_URL = "https://api.yougile.com"

API_TOKEN = os.getenv("YOUGILE_API_TOKEN")
if not API_TOKEN:
    raise RuntimeError(
        "Переменная окружения YOUGILE_API_TOKEN не установлена! "
        "Задайте её в Edit Configurations в PyCharm или через терминал."
    )

HEADERS = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Content-Type": "application/json"
}


@pytest.fixture(scope="function")
def test_project():
    """
    Фикстура создаёт проект перед тестом и удаляет его после.
    Использует поле 'title' (YouGile не принимает name/description).
    """
    unique_title = f"Test Project {uuid.uuid4()}"

    payload = {
        "title": unique_title
    }

    # Создаём проект
    response = requests.post(
        f"{BASE_URL}/api-v2/projects",
        json=payload,
        headers=HEADERS
    )
    assert response.status_code == 201, \
        f"Не удалось создать проект: {response.text}"

    project_data = response.json()
    project_id = project_data["id"]

    yield project_id

    # Teardown: удаляем проект, чтобы не засорять аккаунт
    requests.delete(
        f"{BASE_URL}/api-v2/projects/{project_id}",
        headers=HEADERS
    )
