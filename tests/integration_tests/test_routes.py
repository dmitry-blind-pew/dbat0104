import pytest

from app.models import SentData


@pytest.mark.parametrize("path", ["/", "/results"])
def test_get_returns_200(client, path):
    resp = client.get(path)
    assert resp.status_code == 200


@pytest.mark.parametrize(
    "payload, expected_data",
    [
        ({"name_0": "Ivan"}, {"name_0": "Ivan"}),
        ({"name_0": "Ivan", "name_1": ""}, {"name_0": "Ivan"}),
        ({"name_0": "A", "name_1": "B"}, {"name_0": "A", "name_1": "B"}),
    ],
)
def test_post_redirects_to_results(client, app, payload, expected_data):
    resp = client.post("/", data=payload, follow_redirects=False)
    assert resp.status_code == 302
    assert "/results" in resp.headers["Location"]

    with app.app_context():
        row = SentData.query.order_by(SentData.id.desc()).first()
        assert row is not None
        assert row.data == expected_data
