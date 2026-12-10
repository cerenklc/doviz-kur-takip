import sqlite3

import matplotlib.pyplot as plt
import pandas as pd

VERITABANI = "data/kurlar.db"


def grafik_ciz(para_kodu="USD"):
    with sqlite3.connect(VERITABANI) as baglanti:
        df = pd.read_sql(
            "SELECT tarih, alis FROM kurlar WHERE para_kodu = ? ORDER BY tarih",
            baglanti,
            params=(para_kodu,),
        )

    if df.empty:
        print(f"{para_kodu} için veri yok.")
        return

    df["tarih"] = pd.to_datetime(df["tarih"])

    plt.figure(figsize=(8, 4))
    plt.plot(df["tarih"], df["alis"], marker="o")
    plt.title(f"{para_kodu} alış kuru")
    plt.xlabel("Tarih")
    plt.ylabel("TL")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    dosya = f"data/{para_kodu}_grafik.png"
    plt.savefig(dosya)
    print(f"Grafik kaydedildi: {dosya}")


if __name__ == "__main__":
    grafik_ciz("USD")
