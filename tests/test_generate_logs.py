from scripts.generate_logs import generate_logs


def test_generator_is_reproducible():
    first = generate_logs(rows=20, seed=7)
    second = generate_logs(rows=20, seed=7)
    assert first.equals(second)


def test_generator_includes_quality_cases():
    frame = generate_logs(rows=10)
    assert len(frame) == 15
    assert (frame["http_status"] == "invalid").any()
    assert (frame["response_ms"] < 0).any()


def test_generator_rejects_negative_size():
    try:
        generate_logs(rows=-1)
    except ValueError as exc:
        assert "non-negative" in str(exc)
    else:
        raise AssertionError("negative row count should fail")
