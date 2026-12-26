from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

LATE = {"LIMIT_BAL": 50000, "AGE": 30, "PAY_0": 2, "PAY_2": 2,
        "BILL_AMT1": 45000, "PAY_AMT1": 0}

def test_health():
    r = client.get("/health")
    assert r.status_code == 200

def test_late_payer_is_referred():
    r = client.post("/predict", json=LATE)
    assert r.json()["decision"] == "refer"

def test_underage_rejected():
    r = client.post("/predict", json={**LATE, "AGE": 15})
    assert r.status_code == 422

def test_late_riskier_than_on_time():
    on_time = {**LATE, "PAY_0": -1, "PAY_2": -1}

    late_p = client.post("/predict", json=LATE).json()["probability_of_default"]
    on_time_p = client.post("/predict", json=on_time).json()["probability_of_default"]

    # write your assert here
    assert  late_p>on_time_p