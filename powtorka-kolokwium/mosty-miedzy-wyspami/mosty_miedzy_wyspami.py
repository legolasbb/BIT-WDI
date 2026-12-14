def bridge(board: list[list[int]]) -> tuple[int, int]:
    raise NotImplementedError


if __name__ == "__main__":
    from pathlib import Path

    import pytest

    # Uruchom ten plik w IDE, aby sprawdzić rozwiązanie.
    raise SystemExit(
        pytest.main([str(Path(__file__).with_name("test_mosty_miedzy_wyspami.py"))])
    )
