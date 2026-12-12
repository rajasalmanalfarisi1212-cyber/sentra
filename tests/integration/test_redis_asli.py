import os
import uuid
import pytest
import redis
from app import app, kunci_kunjungan

pytestmark = pytest.mark.integration


@pytest.fixture
def klien_redis():
    klien = redis.Redis(
        host=os.getenv("REDIS_HOST", "127.0.0.1"),
        port=int(os.getenv("REDIS_PORT", "6379")),
        db=int(os.getenv("REDIS_DB", "1")),
        socket_timeout=2,
        decode_responses=True,
    )
    try:
        klien.ping()
    except redis.exceptions.RedisError as exc:
        pytest.skip(f"Redis tidak aktif: {exc}")

    klien.flushdb()
    app.config["TESTING"] = True
    app.config["REDIS_KLIEN"] = klien
    yield klien, app.test_client()
    klien.flushdb()
    app.config["REDIS_KLIEN"] = None


def test_post_dan_get_persisten_di_redis(klien_redis):
    klien, client = klien_redis
    halaman = f"uji-{uuid.uuid4().hex[:8]}"

    r1 = client.post(f"/kunjungan/{halaman}")
    assert r1.status_code == 200
    assert r1.get_json()["total"] == 1

    r2 = client.post(f"/kunjungan/{halaman}")
    assert r2.status_code == 200
    assert r2.get_json()["total"] == 2

    r3 = client.get(f"/kunjungan/{halaman}")
    assert r3.status_code == 200
    assert r3.get_json() == {"halaman": halaman, "total": 2}
    assert klien.get(kunci_kunjungan(halaman)) == "2"
