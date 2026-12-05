"""Komut satırı: python -m tr_sayi_yazi 1234,50 [--tutar] [--bitisik]"""
from __future__ import annotations

import argparse
import sys

from tr_sayi_yazi import tutar_yaziya, yaziya


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="tr-sayi-yazi", description="Sayıyı Türkçe yazıya çevirir.")
    p.add_argument("sayi", help="ör. 1234 ya da 1.234,50")
    p.add_argument("--tutar", action="store_true", help="para tutarı olarak yaz (lira/kuruş)")
    p.add_argument("--bitisik", action="store_true", help="kelimeleri bitişik yaz (çek/senet)")
    a = p.parse_args(argv)
    try:
        print(tutar_yaziya(a.sayi, bitisik=a.bitisik) if a.tutar else yaziya(a.sayi, bitisik=a.bitisik))
    except (ValueError, TypeError) as e:
        print(f"hata: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
