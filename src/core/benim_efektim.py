# ADIM 5 — kendi efektin. Tek kural: kare alır, AYNI BOYUTTA kare döndürür (uint8).
# t = program başlayalı geçen saniye; zamanla değişen efektler için.
from __future__ import annotations

import numpy as np


def popart(kare: np.ndarray, t: float) -> np.ndarray:
    """Örnek: kareyi küçült, dört köşeye farklı renk sırasıyla koy."""
    k = kare[::2, ::2]
    ust = np.hstack([k, 255 - k])
    alt = np.hstack([k[:, :, [1, 2, 0]], k[:, :, [2, 0, 1]]])
    return np.vstack([ust, alt])


def ayna_yuz(kare: np.ndarray, t: float) -> np.ndarray:
    """Sol yarıyı sağ yarıya ayna gibi yansıtır."""
    sonuc = kare.copy()
    yari = kare.shape[1] // 2
    sonuc[:, yari:] = kare[:, :kare.shape[1] - yari][:, ::-1]
    return sonuc


def hayalet(kare: np.ndarray, t: float) -> np.ndarray:
    """Kırmızı kanalı sola, mavi kanalı sağa kaydırarak hayalet etkisi verir."""
    sonuc = kare.copy()
    sonuc[:, :, 0] = np.roll(kare[:, :, 0], -10, axis=1)
    sonuc[:, :, 2] = np.roll(kare[:, :, 2], 10, axis=1)
    return sonuc


def piksel(kare: np.ndarray, t: float) -> np.ndarray:
    """Görüntüyü 16x16 bloklara bölüp retro piksel görünümü verir."""
    h, w = kare.shape[:2]
    kucuk = kare[::16, ::16]
    buyuk = kucuk.repeat(16, axis=0).repeat(16, axis=1)
    return buyuk[:h, :w].copy()


def termal(kare: np.ndarray, t: float) -> np.ndarray:
    """Parlaklığa göre ısı kamerası renklerine boyar (mavi -> kırmızı -> sarı)."""
    g = 0.299 * kare[:, :, 0] + 0.587 * kare[:, :, 1] + 0.114 * kare[:, :, 2]
    r = np.interp(g, [0, 90, 180, 255], [15, 180, 255, 255])
    gr = np.interp(g, [0, 110, 200, 255], [10, 20, 190, 255])
    b = np.interp(g, [0, 80, 170, 255], [120, 200, 30, 180])
    return np.stack([r, gr, b], axis=2).astype(np.uint8)


def dalga(kare: np.ndarray, t: float) -> np.ndarray:
    """Satırları zamana bağlı sinüs dalgasıyla yatay kaydırır."""
    h, w = kare.shape[:2]
    satirlar = np.arange(h)[:, None]
    kayma = (np.sin(satirlar / 18.0 + t * 4.0) * 14.0).astype(np.int32)
    sutunlar = (np.arange(w)[None, :] + kayma) % w
    return kare[satirlar, sutunlar].copy()


EFEKTLER = {
    "Pop-art": popart,
    "Ayna yüz": ayna_yuz,
    "Hayalet": hayalet,
    "Piksel": piksel,
    "Termal": termal,
    "Dalga": dalga,
}
