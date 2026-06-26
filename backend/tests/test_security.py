from app.core.security import hash_password, verify_password, create_access_token, decode_token


def test_password_roundtrip():
    h = hash_password("Secret123!")
    assert verify_password("Secret123!", h)
    assert not verify_password("wrong", h)


def test_jwt_roundtrip():
    t = create_access_token(42, extra={"role": "admin"})
    payload = decode_token(t)
    assert payload["sub"] == "42"
    assert payload["role"] == "admin"
