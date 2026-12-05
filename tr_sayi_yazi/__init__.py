"""Sayıları Türkçe yazıya çevirir: 1234 -> "bin iki yüz otuz dört"."""
from __future__ import annotations

import re
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

__all__ = ["yaziya", "tutar_yaziya"]
__version__ = "0.1.0"

_BIRLER = ["", "bir", "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz"]
_ONLAR = ["", "on", "yirmi", "otuz", "kırk", "elli", "altmış", "yetmiş", "seksen", "doksan"]
_OLCEKLER = ["", "bin", "milyon", "milyar", "trilyon", "katrilyon", "kentilyon"]


def _uc_basamak(n: int) -> list[str]:
    yuz, kalan = divmod(n, 100)
    on, bir = divmod(kalan, 10)
    kelimeler = []
    if yuz:
        if yuz > 1:  # "bir yüz" denmez
            kelimeler.append(_BIRLER[yuz])
        kelimeler.append("yüz")
    if on:
        kelimeler.append(_ONLAR[on])
    if bir:
        kelimeler.append(_BIRLER[bir])
    return kelimeler


def _tam_sayi(n: int) -> list[str]:
    if n == 0:
        return ["sıfır"]
    gruplar = []
    while n:
        n, g = divmod(n, 1000)
        gruplar.append(g)
    if len(gruplar) > len(_OLCEKLER):
        raise ValueError("Sayı çok büyük (en fazla kentilyon basamağı desteklenir).")
    kelimeler: list[str] = []
    for i in range(len(gruplar) - 1, -1, -1):
        g = gruplar[i]
        if not g:
            continue
        if i == 1 and g == 1:  # "bir bin" değil "bin"
            kelimeler.append("bin")
            continue
        kelimeler += _uc_basamak(g)
        if _OLCEKLER[i]:
            kelimeler.append(_OLCEKLER[i])
    return kelimeler


def _decimal(sayi: int | str | Decimal | float) -> Decimal:
    if isinstance(sayi, bool):
        raise TypeError("bool kabul edilmez")
    if isinstance(sayi, float):
        sayi = repr(sayi)  # 0.1 gibi değerler ikili kesir hatası taşımasın
    if isinstance(sayi, str):
        s = sayi.strip().replace(" ", "")
        if "," in s or re.fullmatch(r"-?\d{1,3}(\.\d{3})+", s):  # Türkçe biçim: 1.234,50 / 1.000.000
            s = s.replace(".", "").replace(",", ".")
        sayi = s
    try:
        d = Decimal(sayi)
    except InvalidOperation:
        raise ValueError(f"Sayı değil: {sayi!r}") from None
    if not d.is_finite():
        raise ValueError(f"Sonlu bir sayı değil: {sayi!r}")
    return d


def _birlestir(kelimeler: list[str], bitisik: bool) -> str:
    return ("" if bitisik else " ").join(kelimeler)


def yaziya(sayi: int | str | Decimal, bitisik: bool = False) -> str:
    """Tam sayıyı yazıya çevirir. bitisik=True: çek/senet yazımı ("binikiyüz")."""
    d = _decimal(sayi)
    if d != d.to_integral_value():
        raise ValueError("yaziya() tam sayı ister; kesirli tutar için tutar_yaziya() kullanın.")
    n = int(d)
    kelimeler = (["eksi"] if n < 0 else []) + _tam_sayi(abs(n))
    return _birlestir(kelimeler, bitisik)


def tutar_yaziya(tutar: int | str | Decimal | float, birim: str = "lira", alt_birim: str = "kuruş",
                 bitisik: bool = False) -> str:
    """Para tutarını yazıya çevirir: "1.234,50" -> "bin iki yüz otuz dört lira elli kuruş"."""
    d = _decimal(tutar).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    eksi = d < 0
    ana, alt = divmod(int(abs(d) * 100), 100)
    kelimeler: list[str] = ["eksi"] if eksi else []
    if ana or not alt:
        kelimeler += _tam_sayi(ana) + [birim]
    if alt:
        kelimeler += _tam_sayi(alt) + [alt_birim]
    return _birlestir(kelimeler, bitisik)
