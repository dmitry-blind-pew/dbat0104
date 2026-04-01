import os
import tempfile
import shutil

import pytest

from app import create_app
from app.extensions import db


@pytest.fixture()
def app():
    """
    Создает изолированное Flask-приложение:
        - создает временную директорию и файл SQLite-базы
        - подготавливает тестовое окружение
        - пересоздает схему БД
        - создает и передает объект приложения
        - после завершения теста выполняет teardown
    Args:
    Returns:
    """
    temp_dir = tempfile.mkdtemp()
    db_path = os.path.join(temp_dir, "test.db")

    test_config = {
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": f"sqlite:///{db_path}",
        "SQLALCHEMY_TRACK_MODIFICATIONS": False,
    }

    app = create_app(test_config=test_config)

    with app.app_context():
        db.drop_all()
        db.create_all()

    yield app

    with app.app_context():
        db.session.remove()
        db.drop_all()
        db.engine.dispose()

    shutil.rmtree(temp_dir, ignore_errors=True)


@pytest.fixture()
def client(app):
    """
    Возвращает HTTP-клиент Flask для тестирования роутов.
    Args:
        app - фикстура, поднимающая тестовое Flask-приложение на временной БД
    Returns:
        HTTP-клиент Flask
    """
    return app.test_client()
