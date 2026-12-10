def sum_boxes(box: list) -> int:
    raise NotImplementedError


if __name__ == "__main__":
    from pathlib import Path

    import pytest

    # Uruchom ten plik w IDE, aby sprawdzić rozwiązanie.
    raise SystemExit(
        pytest.main([str(Path(__file__).with_name("test_liczby_w_pudelkach.py"))])
    )
