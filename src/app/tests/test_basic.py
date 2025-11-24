from src.app.db.session import engine


def test_engine_connect():
    conn = engine.connect()
    conn.close()
    assert True

# src/app/tests/test_basic.py

def test_basico():
    assert 1 + 1 == 2
