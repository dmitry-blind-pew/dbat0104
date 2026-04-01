from flask import Flask

from .config import Config
from .extensions import db
from .routes import main_route_mod


def create_app(*, test_config: dict | None = None) -> Flask:
    """
    Создает и настраивает экземпляр Flask-приложения (по умолчанию загружает конфигурацию из класса `Config`).
    Args:
        test_config: dict - при передаче переопределяет параметры для тестового окружения
    Returns:
        экземпляр Flask-приложения
    """
    app = Flask(__name__, template_folder="../templates")
    app.config.from_object(Config)
    if test_config:
        app.config.update(test_config)

    db.init_app(app)
    app.register_blueprint(main_route_mod)

    with app.app_context():
        db.create_all()

    return app
