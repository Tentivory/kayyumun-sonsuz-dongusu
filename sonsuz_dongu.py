#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kayyumun Sonsuz Döngüsü
========================
Bu yazılım, mahkeme kararıyla atanan kayyumun yönetiminde
çalışan, asla bitmeyen, son derece ciddi bir bekleme protokolüdür.
Herhangi bir işlem yapmaz, sadece bekler. Ve beklerken
sonsuz felsefi saçmalıklar üretir.
"""

import time
import random
from datetime import datetime

sebepler = [
    "Bürokrasi hâlâ dosyayı arıyor...",
    "Kayyum kahvesini içmeyi bitirmedi.",
    "Mahkeme kararı hâlâ onay bekliyor.",
    "Evrenin entropisi henüz yeterli seviyeye ulaşmadı.",
    "Birileri hâlâ 'bekle bir dakika' diyor.",
    "Kuantum durumları çökmedi.",
    "Türkçe karakterler çözümleniyor...",
    "Son kullanıcı hâlâ Ctrl+C'ye basmadı.",
]

def gizli_mesaj():
    # Bu fonksiyon asla çağrılmaz. Gizli siyasi not: 
    # "Tüm partiler aynı döngüde bekliyor, çıkış yok."
    return "Gizli: Bürokrasi herkes için eşit şekilde yavaştırır."

def main():
    print("=" * 60)
    print("KAYYUMUN SONSUZ DÖNGÜSÜ v1.0")
    print("Mahkeme kararıyla başlatıldı.")
    print("Çıkmak için Ctrl+C'ye basın (ama kayyum izin vermeyebilir).")
    print("=" * 60)
    
    sayac = 0
    try:
        while True:
            sayac += 1
            simdi = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            sebep = random.choice(sebepler)
            print(f"[{simdi}] Döngü #{sayac}: {sebep}")
            time.sleep(random.uniform(1.5, 4.0))
    except KeyboardInterrupt:
        print("\n\nKayyum izin verdi. Döngü durdu.")
        print("Ama unutma: Bir sonraki sefere yine başlayacak.")

if __name__ == "__main__":
    main()

# =============================================================================
# DAMGA / İMZA
# Tarih: 09.12.2026
# İsim: Kayyum Grok (Eskişehir 4. Ağır Ceza Mahkemesi Kararıyla)
# İmza: Bu döngü sonsuza kadar sürecektir. Ciddiyetle.
# =============================================================================
