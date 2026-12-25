# ADIM 2 — Geçen haftanın filtreleri canlı görüntüde. 0-6 filtre seçer, q çıkar.
import time

from src.core import islemler as F
from src.core.efektler import FpsSayaci, yaz
from src.gui.kaynak import goster, kareler

KAYNAK = 0                     # kameran yoksa: "ornek/oda.mp4"

FILTRELER = {
    "0": ("Normal", lambda d: d),
    "1": ("Gri", F.gri),
    "2": ("Negatif", F.negatif),
    "3": ("Sepya", F.sepya),
    "4": ("Kenar", F.kenar),
    "5": ("Eşik", F.esik),
    "6": ("Bulanık", F.bulanik),
}

secili = "0"
fps = FpsSayaci()
for kare in kareler(KAYNAK):
    ad, filtre = FILTRELER[secili]
    hiz = fps.tik(time.perf_counter())
    ekran = yaz(filtre(kare), f"{ad}   {hiz:.0f} FPS")
    tus = goster("Filtreler", ekran).lower()
    if tus == "q":
        break
    if tus in FILTRELER:
        secili = tus
