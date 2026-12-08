import pytest

pytest.importorskip("fastapi")
pytest.importorskip("httpx")
from fastapi.testclient import TestClient  # noqa: E402

from jobfeed.api import app  # noqa: E402

client = TestClient(app)


def test_jobs_endpoint_filters_and_sorts():
    r = client.get("/jobs", params={"city": "Pune", "q": "analyst"})
    assert r.status_code == 200
    body = r.json()
    assert isinstance(body, list) and body
    assert all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in body)
    dates = [j["posted_on"] for j in body]
    assert dates == sorted(dates, reverse=True)


def test_jobs_endpoint_no_params_returns_fresher_feed():
    assert len(client.get("/jobs").json()) == 206


def test_fresher_only_false_via_query_string():
    assert len(client.get("/jobs", params={"fresher_only": "false"}).json()) > 206
