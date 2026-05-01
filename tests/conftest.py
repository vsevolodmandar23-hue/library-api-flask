import pytest

from main import create_app
from models.book import BOOKS


@pytest.fixture()
def client():
    BOOKS.clear()
    app = create_app()
    app.config.update(TESTING=True)
    with app.test_client() as client:
        yield client
    BOOKS.clear()
