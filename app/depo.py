import sqlite3
from datetime import datetime

from app.kur_cek import kurlari_getir

VERITABANI = "data/kurlar.db"


def tablo_hazirla(baglanti):
    baglanti.execute("""
        CREATE TABLE IF NOT EXISTS kurlar (
            tarih TEXT,
            para_kodu TEXT,
            alis REAL,
            PRIMARY KEY (tarih, para_kodu)
        )
    """)


def kaydet():
    tarih, kurlar = kurlari_getir()
    tarih_iso = datetime.strptime(tarih, "%d.%m.%Y").strftime("%Y-%m-%d")

    with sqlite3.connect(VERITABANI) as baglanti:
        tablo_hazirla(baglanti)
        for kod, alis in kurlar.items():
            baglanti.execute(
                "INSERT OR REPLACE INTO kurlar VALUES (?, ?, ?)",
                (tarih_iso, kod, alis),
            )

    print(f"{tarih_iso} tarihli {len(kurlar)} kur kaydedildi.")


if __name__ == "__main__":
    kaydet()

