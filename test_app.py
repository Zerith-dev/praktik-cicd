import pytest

from app import tambah, kurang, kali, bagi


def test_tambah():
    assert tambah(2, 3) == 5


def test_kurang():
    assert kurang(5, 3) == 2


def test_kali():
    assert kali(4, 3) == 12


def test_bagi():
    assert bagi(10, 2) == 5


def test_bagi_nol():
    with pytest.raises(ValueError):
        bagi(1, 0)
