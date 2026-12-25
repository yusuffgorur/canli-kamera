# Canlı Kamera Atölyesi

Python ile Programlama dersi son ders atölyesi kapsamında geliştirdiğim canlı kamera projesi.
Kamera ya da örnek video (`ornek/oda.mp4`) üzerinde canlı filtreler, hareket dedektörü, HSV görünmezlik pelerini ve kendi yazdığım özel efektleri içerir.

## Kurulum

```bash
python -m pip install -r gereksinimler.txt
```

## Çalıştırma

Kameranız yoksa dosyaların başındaki `KAYNAK` satırını `"ornek/oda.mp4"` yapabilirsiniz (`canli_kamera.py` için doğrudan argüman da verilebilir).

### Adım adım dosyalar
```bash
python adim1_kamera.py      # Kamerayı aç ve canlı göster
python adim2_filtreler.py   # 0-6 arası canlı filtreler ve FPS sayacı
python adim3_hareket.py     # İki kare farkı, hareket kutusu ve alarm
python adim4_pelerin.py     # HSV renk maskesi ile görünmezlik pelerini
python adim5_efektim.py     # Kendi yazdığım efektler (Boşluk ile geçiş)
```

### Tek pencereli uygulama
Tüm özellikleri tek pencerede kullanmak için:

```bash
python canli_kamera.py
# veya örnek video ile:
python canli_kamera.py ornek/oda.mp4
```

| Tuş | Görev |
| --- | --- |
| `0`–`6` | Filtre seç (`Normal`, `Gri`, `Negatif`, `Sepya`, `Kenar`, `Eşik`, `Bulanık`) |
| `h` | Hareket dedektörü ve alarm modu |
| `b` | Arka planı al (görünmezlik pelerini için) |
| `r` | Ortadaki bölgeden renk tonu seç |
| `p` | Görünmezlik pelerini modu |
| `e` | Özel efektler (`Pop-art`, `Ayna yüz`, `Hayalet`, `Piksel`, `Termal`, `Dalga`) |
| `s` | Anlık fotoğrafı `cekilenler/` klasörüne kaydet |
| `q` | Çıkış |

## Kontrol

Çekirdek fonksiyonları kamerasız doğrulamak için:

```bash
python kontrol.py
```

Beklenen çıktı: `7 / 7 tamam`.

## Gizlilik Notu

Alarm ya da `s` tuşuyla çekilen görüntüler yalnızca yerel `cekilenler/` klasörüne yazılır; bu klasör `.gitignore` içinde olduğu için GitHub'a gönderilmez.
