from app.repository import get_all_records, save_form_data


def test_save_form_data_skips_empty_values(app):
    with app.app_context():
        save_form_data({"name_0": "Ivan", "name_1": " ", "name_2": ""})
        rows = get_all_records()
        assert rows[0].data == {"name_0": "Ivan"}


def test_get_all_records_sorted_desc(app):
    with app.app_context():
        save_form_data({"name_0": "first"})
        save_form_data({"name_0": "second"})

        rows = get_all_records()
        assert len(rows) == 2
        assert rows[0].id > rows[1].id
