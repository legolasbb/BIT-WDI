def cycle(values: list[int], start: int) -> int:
    raise NotImplementedError


if __name__ == "__main__":
    from pathlib import Path

    import pytest

    # Uruchom ten plik w IDE, aby sprawdzić rozwiązanie.
    raise SystemExit(
        pytest.main([str(Path(__file__).with_name("test_najkrotszy_cykl.py"))])
    )
