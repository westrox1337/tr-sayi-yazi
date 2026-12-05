# tr-sayi-yazi

Sayıları ve para tutarlarını Türkçe yazıya çevirir. Fatura, çek, senet ve makbuz için.
Bağımlılık yok, sadece Python standart kütüphanesi.

**Tarayıcıda dene:** https://westrox1337.github.io/tr-sayi-yazi/

```python
from tr_sayi_yazi import yaziya, tutar_yaziya

yaziya(1234)                     # 'bin iki yüz otuz dört'
yaziya(1001000)                  # 'bir milyon bin'
yaziya(-45)                      # 'eksi kırk beş'
yaziya(1234, bitisik=True)       # 'binikiyüzotuzdört'  (çek/senet yazımı)

tutar_yaziya("1.234,50")         # 'bin iki yüz otuz dört lira elli kuruş'
tutar_yaziya(0.75)               # 'yetmiş beş kuruş'
tutar_yaziya("5.5", birim="dolar", alt_birim="sent")  # 'beş dolar elli sent'
```

## Kurallar

- "bir yüz" / "bir bin" denmez: `100 -> yüz`, `1000 -> bin`, ama `1000000 -> bir milyon`.
- Metin girdide Türkçe biçim desteklenir: `"1.234,50"`, `"1.000.000"`. `"1.5"` ise bir buçuktur.
- Kuruş iki basamağa yarım yukarı yuvarlanır: `9,999 -> on lira`.
- `float` güvenli işlenir (`0.1` gerçekten on kuruş olur), ama kesinlik için `Decimal` ya da metin önerilir.
- En büyük basamak: kentilyon (10^18).

## Komut satırı

```
pip install .
tr-sayi-yazi 1.234,50 --tutar
tr-sayi-yazi 1234 --bitisik
```

## Test

```
pip install pytest
python -m pytest
```

Lisans: MIT
