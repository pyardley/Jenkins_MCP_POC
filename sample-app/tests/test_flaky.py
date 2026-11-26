import os


def test_retry_budget():
    seed = os.environ.get("FLAKY_SEED", "")
    if seed == "7":
        raise AssertionError(
            "test_retry_budget fails only when FLAKY_SEED=7; unset FLAKY_SEED to pass"
        )
