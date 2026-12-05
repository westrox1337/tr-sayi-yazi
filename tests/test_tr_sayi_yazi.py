from decimal import Decimal

import pytest

from tr_sayi_yazi import tutar_yaziya, yaziya
from tr_sayi_yazi.__main__ import main


@pytest.mark.parametrize("sayi,beklenen", [
    (0, "sıfır"),
    (7, "yedi"),
    (10, "on"),
    (19, "on dokuz"),
    (100, "yüz"),
    (101, "yüz bir"),
    (200, "iki yüz"),
    (999, "dokuz yüz doksan dokuz"),
    (1000, "bin"),
    (1001, "bin bir"),
    (1234, "bin iki yüz otuz dört"),
    (2000, "iki bin"),
    (10000, "on bin"),
    (100000, "yüz bin"),
    (101000, "yüz bir bin"),
    (1000000, "bir milyon"),
    (1001000, "bir milyon bin"),
    (2500000000, "iki milyar beş yüz milyon"),
    (-45, "eksi kırk beş"),
])
def test_yaziya(sayi, beklenen):
    assert yaziya(sayi) == beklenen


def test_bitisik():
    assert yaziya(1234, bitisik=True) == "binikiyüzotuzdört"


def test_metin_ve_decimal_girdi():
    assert yaziya("1.000.000") == "bir milyon"
    assert tutar_yaziya("1.500") == "bin beş yüz lira"  # Türkçe binlik ayıracı
    assert tutar_yaziya("1.5") == "bir lira elli kuruş"
    assert yaziya(Decimal("42")) == "kırk iki"
    assert yaziya("42,00") == "kırk iki"


@pytest.mark.parametrize("tutar,beklenen", [
    ("1.234,50", "bin iki yüz otuz dört lira elli kuruş"),
    (Decimal("0.75"), "yetmiş beş kuruş"),
    (0, "sıfır lira"),
    (12, "on iki lira"),
    (0.1, "on kuruş"),
    ("9,999", "on lira"),  # 9,999 -> 10,00 (yarım yukarı yuvarlama)
    ("-3,05", "eksi üç lira beş kuruş"),
])
def test_tutar_yaziya(tutar, beklenen):
    assert tutar_yaziya(tutar) == beklenen


def test_tutar_birim_degistirme():
    assert tutar_yaziya("5.5", birim="dolar", alt_birim="sent") == "beş dolar elli sent"


@pytest.mark.parametrize("hatali", ["abc", "", "nan", "inf", "1,5"])
def test_hatali_girdi(hatali):
    with pytest.raises(ValueError):
        yaziya(hatali)


def test_bool_reddedilir():
    with pytest.raises(TypeError):
        yaziya(True)


def test_cok_buyuk():
    with pytest.raises(ValueError):
        yaziya(10 ** 21)
    assert yaziya(10 ** 18) == "bir kentilyon"


def test_cli(capsys):
    assert main(["1.234,50", "--tutar"]) == 0
    assert capsys.readouterr().out.strip() == "bin iki yüz otuz dört lira elli kuruş"
    assert main(["abc"]) == 1
