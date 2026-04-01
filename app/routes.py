from flask import Blueprint, redirect, render_template, request, url_for

from .repository import get_all_records, save_form_data


main_route_mod = Blueprint("main", __name__)


@main_route_mod.route("/", methods=["GET", "POST"])
def index():
    """
    Показывает форму и обрабатывает ее отправку. Поддерживает 2 сценария:
    "GET": отдает шаблон с формой.
    "POST": получает данные из формы, выполняет редирект на страницу результатов.
    Args:
    Returns:
        Для "GET" - возвращает HTML-страницу формы ("index.html").
        Для "POST" - возвращает HTTP-редирект на страницу результатов ("/results")
    """
    if request.method == "POST":
        save_form_data(form_data=request.form.to_dict())
        return redirect(url_for("main.results"))
    return render_template("index.html")


@main_route_mod.route("/results", methods=["GET"])
def results():
    """
    Отображает список сохраненных данных из БД.
    Args:
    Returns:
        возвращает страницу результатов ("/results")
    """
    records = get_all_records()
    return render_template("results.html", records=records)
