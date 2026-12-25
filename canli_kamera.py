# Canlı Kamera — Tüm özellikleri tek pencerede birleştiren uygulama.
# Tuşlar:
#   0-6 : filtre seç (Normal, Gri, Negatif, Sepya, Kenar, Eşik, Bulanık)
#   h   : hareket dedektörü ve alarm
#   b   : arka planı kaydet (pelerin için)
#   r   : ortadaki kareden pelerin rengini seç
#   p   : görünmezlik pelerini
#   e   : sıradaki özel efekt
#   s   : ekrandaki kareyi cekilenler/ klasörüne kaydet
#   q   : çıkış
from __future__ import annotations

import sys
import time
from pathlib import Path

from src.core import efektler as E
from src.core import islemler as F
from src.core.benim_efektim import EFEKTLER
from src.gui.kaynak import goster, kareler

KAYNAK: int | str = 0          # kameran yoksa: "ornek/oda.mp4"
KLASOR = Path("cekilenler")

FILTRELER = {
    "0": ("Normal", lambda d: d),
    "1": ("Gri", F.gri),
    "2": ("Negatif", F.negatif),
    "3": ("Sepya", F.sepya),
    "4": ("Kenar", F.kenar),
    "5": ("Eşik", F.esik),
    "6": ("Bulanık", F.bulanik),
}


def sonraki_dosya(klasor: Path, on_ek: str) -> Path:
    klasor.mkdir(exist_ok=True)
    mevcut = sorted(klasor.glob(f"{on_ek}_*.png"))
    no = 1
    if mevcut:
        son = mevcut[-1].stem.split("_")[-1]
        if son.isdigit():
            no = int(son) + 1
    return klasor / f"{on_ek}_{no:03d}.png"


class CanliKamera:
    """Tüm modları (filtre, hareket, pelerin, özel efekt) tek pencerede yönetir."""

    def __init__(self, klasor: Path = KLASOR) -> None:
        self.klasor = klasor
        self.mod = "filtre"
        self.filtre_tusu = "0"
        self.efekt_adlari = list(EFEKTLER)
        self.efekt_no = 0
        self.alarm = E.Alarm(esik_orani=1.0, bekleme=2.0)
        self.once = None
        self.ton = 60          # 60 = yeşil
        self.arka_plan = None
        self.fps = E.FpsSayaci()
        self.baslangic = time.perf_counter()
        self.mesaj = ""
        self.mesaj_bitis = 0.0

    def bildir(self, metin: str, an: float, sure: float = 2.5) -> None:
        self.mesaj = metin
        self.mesaj_bitis = an + sure

    def kare_isle(self, kare, an: float):
        hiz = self.fps.tik(an)
        etiket = ""

        if self.mod == "filtre":
            ad, fn = FILTRELER[self.filtre_tusu]
            ekran = fn(kare)
            etiket = ad
        elif self.mod == "hareket":
            simdi = E.hazirla(kare)
            ekran = kare
            oran = 0.0
            if self.once is not None:
                maske = E.hareket_maskesi(self.once, simdi)
                oran = E.hareket_orani(maske)
                if self.alarm.guncelle(oran, an):
                    yol = sonraki_dosya(self.klasor, "alarm")
                    F.kaydet(kare, str(yol))
                    self.bildir("ALARM! foto kaydedildi", an)
                ekran = E.cerceve_ciz(ekran, E.hareket_kutusu(maske))
            self.once = simdi
            etiket = f"Hareket %{oran:.1f}"
        elif self.mod == "pelerin":
            if self.arka_plan is None:
                y, x = kare.shape[0] // 2, kare.shape[1] // 2
                ekran = E.cerceve_ciz(kare, (x - 20, y - 20, x + 20, y + 20))
                etiket = f"Pelerin (ton {self.ton}) - b: arka plan"
            else:
                maske = E.temizle(E.renk_maskesi(kare, self.ton))
                ekran = E.pelerin(kare, self.arka_plan, maske)
                etiket = "Pelerin"
        else:
            ad = self.efekt_adlari[self.efekt_no]
            ekran = EFEKTLER[ad](kare, an - self.baslangic)
            etiket = ad

        ekran = E.yaz(ekran, f"{etiket}   {hiz:.0f} FPS", x=10, y=10)
        if self.mesaj and an < self.mesaj_bitis:
            ekran = E.yaz(ekran, self.mesaj, x=10, y=ekran.shape[0] - 34)
        return ekran

    def tus_isle(self, tus: str, kare, ekran, an: float) -> bool:
        tus = tus.lower()
        if tus == "q":
            return False
        if tus in FILTRELER:
            self.mod = "filtre"
            self.filtre_tusu = tus
        elif tus == "h":
            self.mod = "hareket"
            self.once = None
        elif tus == "b":
            self.arka_plan = kare.copy()
            self.bildir("Arka plan alındı", an)
        elif tus == "r":
            self.ton = E.ton_sec(kare)
            self.bildir(f"Renk tonu: {self.ton}", an)
        elif tus == "p":
            self.mod = "pelerin"
            if self.arka_plan is None:
                self.bildir("Önce b ile arka plan al", an)
        elif tus == "e":
            if self.mod == "efekt":
                self.efekt_no = (self.efekt_no + 1) % len(self.efekt_adlari)
            else:
                self.mod = "efekt"
        elif tus == "s":
            yol = sonraki_dosya(self.klasor, "foto")
            F.kaydet(ekran, str(yol))
            self.bildir("Fotoğraf kaydedildi", an)
        return True


def calistir(kaynak: int | str = KAYNAK) -> None:
    uygulama = CanliKamera()
    for kare in kareler(kaynak):
        an = time.perf_counter()
        ekran = uygulama.kare_isle(kare, an)
        tus = goster("Canli Kamera", ekran)
        if not uygulama.tus_isle(tus, kare, ekran, an):
            break


if __name__ == "__main__":
    hedef: int | str = KAYNAK
    if len(sys.argv) > 1:
        hedef = int(sys.argv[1]) if sys.argv[1].isdigit() else sys.argv[1]
    calistir(hedef)
