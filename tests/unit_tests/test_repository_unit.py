from types import SimpleNamespace
from unittest.mock import MagicMock

import app.repository as repository


def test_save_form_data_adds_and_commits(monkeypatch):
    model = SimpleNamespace(data={"name_0": "Ivan"})
    sent_data_mock = MagicMock(return_value=model)
    session_mock = MagicMock()

    monkeypatch.setattr(repository, "SentData", sent_data_mock)
    monkeypatch.setattr(repository, "db", SimpleNamespace(session=session_mock))

    repository.save_form_data({"name_0": "Ivan", "name_1": ""})

    sent_data_mock.assert_called_once_with(data={"name_0": "Ivan"})
    session_mock.add.assert_called_once_with(model)
    session_mock.commit.assert_called_once()


def test_get_all_records_returns_data(monkeypatch):
    expected = [{"name_0": "Ivan"}]
    desc_token = object()

    query_mock = MagicMock()
    query_mock.order_by.return_value.all.return_value = expected

    id_mock = MagicMock()
    id_mock.desc.return_value = desc_token

    fake_model = SimpleNamespace(id=id_mock, query=query_mock)
    monkeypatch.setattr(repository, "SentData", fake_model)

    result = repository.get_all_records()

    query_mock.order_by.assert_called_once_with(desc_token)
    assert result == expected
