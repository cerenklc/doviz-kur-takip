import requests
import xml.etree.ElementTree as ET

URL = "https://www.tcmb.gov.tr/kurlar/today.xml"


def kurlari_getir():
    cevap = requests.get(URL, timeout=10)
    cevap.raise_for_status()

    kok = ET.fromstring(cevap.content)
    tarih = kok.attrib["Tarih"]

    kurlar = {}
    for para in kok.findall("Currency"):
        kod = para.attrib["CurrencyCode"]
        alis = para.findtext("ForexBuying")
        if alis:
            kurlar[kod] = float(alis)

    return tarih, kurlar


if __name__ == "__main__":
    tarih, kurlar = kurlari_getir()
    print("Tarih:", tarih)
    print("USD alış:", kurlar.get("USD"))
