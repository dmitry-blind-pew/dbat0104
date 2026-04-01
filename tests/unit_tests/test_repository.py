from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

import app.repository as repository


@pytest.mark.parametrize(
    "payload, expected_clean",
    [
        ({"name_0": "Ivan"}, {"name_0": "Ivan"}),
        ({"name_0": "Ivan", "name_1": ""}, {"name_0": "Ivan"}),
        ({"name_0": "  ", "name_1": "Alex"}, {"name_1": "Alex"}),
    ],
)
def test_save_form_data_filters_empty_and_commits(monkeypatch, payload, expected_clean):
    model_instance = SimpleNamespace(data=expected_clean)
    sent_data_mock = MagicMock(return_value=model_instance)
    session_mock = MagicMock()

    monkeypatch.setattr(repository, "SentData", sent_data_mock)
    monkeypatch.setattr(repository, "db", SimpleNamespace(session=session_mock))

    repository.save_form_data(payload)

    sent_data_mock.assert_called_once_with(data=expected_clean)
    session_mock.add.assert_called_once_with(model_instance)
    session_mock.commit.assert_called_once()


def test_get_all_records_returns_query_result(monkeypatch):
    expected = [SimpleNamespace(id=2), SimpleNamespace(id=1)]
    desc_token = object()

    query_mock = MagicMock()
    query_mock.order_by.return_value.all.return_value = expected
    id_mock = MagicMock()
    id_mock.desc.return_value = desc_token

    fake_sent_data = SimpleNamespace(id=id_mock, query=query_mock)
    monkeypatch.setattr(repository, "SentData", fake_sent_data)

    result = repository.get_all_records()

    id_mock.desc.assert_called_once()
    query_mock.order_by.assert_called_once_with(desc_token)
    assert result == expected
