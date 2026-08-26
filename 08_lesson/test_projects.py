import requests
import uuid
from conftest import BASE_URL, HEADERS


class TestProjectsAPI:

    # --- [POST] /api-v2/projects ---

    def test_post_create_project_positive(self):
        """Позитивный тест: создание проекта с валидным title."""
        unique_title = f"AutoTest Project {uuid.uuid4()}"
        payload = {
            "title": unique_title
        }

        response = requests.post(
            f"{BASE_URL}/api-v2/projects",
            json=payload,
            headers=HEADERS
        )

        assert response.status_code == 201
        data = response.json()
        assert "id" in data and isinstance(data["id"], str)

    def test_post_create_project_negative_missing_title(self):
        """Негативный тест: попытка создания проекта
        без обязательного поля title."""
        payload = {}

        response = requests.post(
            f"{BASE_URL}/api-v2/projects",
            json=payload,
            headers=HEADERS
        )

        # Ожидается ошибка валидации (400), т.к. title обязателен
        assert response.status_code == 400
        assert ("title" in response.text.lower()
                or "error" in response.text.lower())

    # --- [GET] /api-v2/projects/{id} ---

    def test_get_project_by_id_positive(self, test_project):
        """Позитивный тест: получение данных проекта по существующему ID."""
        project_id = test_project
        response = requests.get(
            f"{BASE_URL}/api-v2/projects/{project_id}",
            headers=HEADERS
        )

        assert response.status_code == 200
        data = response.json()
        assert data["id"] == project_id
        assert "title" in data

    def test_get_project_by_id_negative_not_found(self):
        """Негативный тест: получение данных несуществующего проекта."""
        fake_id = "non-existent-id-12345"
        response = requests.get(
            f"{BASE_URL}/api-v2/projects/{fake_id}",
            headers=HEADERS
        )

        # Ожидается 404 Not Found
        assert response.status_code == 404

    # --- [PUT] /api-v2/projects/{id} ---

    def test_put_update_project_positive(self, test_project):
        """Позитивный тест: обновление названия проекта (title)."""
        project_id = test_project
        new_title = f"Updated Title {uuid.uuid4()}"
        payload = {
            "title": new_title
        }

        response = requests.put(
            f"{BASE_URL}/api-v2/projects/{project_id}",
            json=payload,
            headers=HEADERS
        )

        assert response.status_code == 200
        data = response.json()
        assert "id" in data and isinstance(data["id"], str)

    def test_put_update_project_negative_invalid_type(self, test_project):
        """Негативный тест: передача неверного типа
        данных в поле title (число вместо строки)."""
        project_id = test_project
        payload = {
            "title": 12345  # неверный тип
        }

        response = requests.put(
            f"{BASE_URL}/api-v2/projects/{project_id}",
            json=payload,
            headers=HEADERS
        )

        # Ожидается ошибка валидации (400)
        assert response.status_code == 400
