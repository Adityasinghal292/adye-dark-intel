from app.services.risk import compute_risk


def test_compute_risk_bounds():
    assert compute_risk(0) == 0
    assert compute_risk(200) == 100
    assert compute_risk(10, tags=["c2"], kev=True) == 60
