from .extensions import db
from .models import SentData


def save_form_data(*, form_data: dict[str, str]) -> None:
    """
    Сохраняет данные формы в БД, исключая пустые значения.
    Args:
        form_data: dict[str, str] - данные из формы.
    Returns:
        None.
    """
    clean_data = {key: value for key, value in form_data.items() if value.strip()}
    new_data = SentData(data=clean_data)
    db.session.add(new_data)
    db.session.commit()


def get_all_records() -> list[SentData]:
    """
    Возвращает все записи, отсортированные по убыванию id.
    Args:
    Returns:
        list[SentData] - список сохраненных данных из БД.
    """
    return SentData.query.order_by(SentData.id.desc()).all()
