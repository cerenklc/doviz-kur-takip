# Döviz Kur Takip

Türkiye Cumhuriyet Merkez Bankası'nın (TCMB) günlük döviz kurlarını çeken, bunları SQLite veritabanında saklayan ve zamanla değişimini grafikle gösteren küçük bir Python projesi.

## Ne Yapar?

1. **Kur çekme (`app/kur_cek.py`):** TCMB'nin günlük kur XML dosyasını indirir ve para birimlerinin alış kurlarını okur.
2. **Kaydetme (`app/depo.py`):** Çekilen kurları `data/kurlar.db` adlı SQLite veritabanına yazar. Aynı gün ve aynı para birimi için tekrar çalıştırıldığında kayıt çoğalmaz, üzerine yazılır.
3. **Grafik (`app/grafik.py`):** Veritabanındaki geçmiş kurları okuyup seçilen para birimi için bir çizgi grafiği üretir ve `data/` klasörüne PNG olarak kaydeder.

## Veri Kaynağı

Kurlar, TCMB'nin günlük XML dosyasından alınır:
https://www.tcmb.gov.tr/kurlar/today.xml

Dosya her para birimi için bir `Currency` bloğu içerir. Bu projede `ForexBuying` (alış) değeri kullanılır.

## Veritabanı Şeması

Tek bir tablo: `kurlar`

| Sütun | Tip | Açıklama |
|---|---|---|
| tarih | TEXT | `YYYY-MM-DD` biçiminde tarih |
| para_kodu | TEXT | Örneğin `USD`, `EUR` |
| alis | REAL | Alış kuru (TL) |

`(tarih, para_kodu)` çifti birincil anahtar olduğu için her gün her para birimi yalnızca bir kez kaydedilir.

## Kurulum

```bash
git clone https://github.com/cerenklc/doviz-kur-takip.git
cd doviz-kur-takip

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install requests pandas matplotlib
```

## Kullanım

Kurları çek ve kaydet:

```bash
python -m app.depo
```

Yalnızca bir kur değerini görmek için:

```bash
python -m app.kur_cek
```

USD grafiğini çiz:

```bash
python -m app.grafik
```

Grafik `data/USD_grafik.png` olarak kaydedilir. Başka bir para birimi için `app/grafik.py` içindeki `grafik_ciz("USD")` çağrısını değiştirebilirsin.

## Notlar

- Grafiğin anlamlı bir çizgi göstermesi için birkaç gün boyunca `python -m app.depo` komutunu çalıştırmak gerekir. Tek günlük veriyle grafik tek bir nokta gösterir.
- TCMB dosyası internet bağlantısı gerektirir. Bağlantı zaman aşımına uğrarsa script hata verir ve veritabanına bir şey yazmaz.
- Veritabanı dosyası (`data/*.db`) ve grafik dosyaları (`data/*.png`) `.gitignore` ile repoya dahil edilmez. Yani veriler her bilgisayarda kendi başına birikir.

## Sınırlamalar

- Yalnızca TCMB'nin yayımladığı para birimleri ve alış kurları kullanılır.
- Otomatik zamanlama yoktur. Kurları düzenli kaydetmek için scripti elle çalıştırmak gerekir.
- Bu bir eğitim ve kişisel takip projesidir. Finansal karar vermek için kullanılmamalıdır.
