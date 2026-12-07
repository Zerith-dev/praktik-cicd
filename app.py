"""Aplikasi kalkulator sederhana untuk praktik CI/CD."""


def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


def kali(a, b):
    return a * b


def bagi(a, b):
    if b == 0:
        raise ValueError("Pembagi tidak boleh nol")
    return a / b


if __name__ == "__main__":
    print("Praktik CI/CD - Kalkulator Sederhana")
    print("10 + 5 =", tambah(10, 5))
    print("10 - 5 =", kurang(10, 5))
    print("10 * 5 =", kali(10, 5))
    print("10 / 5 =", bagi(10, 5))
