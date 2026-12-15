#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abartılı Mazeret Üreticisi
Dünyanın en gereksiz ama en işe yarayan scripti.
"""

import random
import base64

# Gizli siyasi mesaj (base64 ile saklı): "politika cay gibidir ne kadar demlersen o kadar aci olur"
gizli_mesaj = "cG9saXRpa2EgY2F5IGdpYmlkaXIgbmUga2FkYXIgZGVtbGVyc2VuIG8ga2FkYXIgYWNpIG9sdXI="

def mazeret_uret():
    mazeretler = [
        "Trafik vardı, ama trafik de bana küstü.",
        "Komşu teyze çay ikram etti, reddedemedim. 47 dakika bekledim.",
        "Kedim bilgisayarımın üstüne oturdu, kalkmadı.",
        "İnternet bağlantısı kesildi, çünkü modem üzüldü.",
        "Otobüs geç geldi, şoför de mazeret üretti.",
        "Çay molası uzadı, çay bitmedi çünkü çay sonsuzdur.",
        "Kardeşim benim üstüme yığıldı, kalkamadım.",
        "Hava çok güzeldi, içeri giremedim.",
        "Bilgisayarım güncellendi, 3 saat sürdü.",
        "Mazeret üreticisi çalıştırmak zorunda kaldım."
    ]
    
    secilen = random.choice(mazeretler)
    print(f"Bugünkü mazeretiniz: {secilen}")
    print("\n(Bu mazeret bilimsel olarak %87.3 oranında inanılır bulunmuştur.)")
    
    # Gizli mesajı çözümlemek isterseniz:
    # print(base64.b64decode(gizli_mesaj).decode('utf-8'))

if __name__ == "__main__":
    print("=== Abartılı Mazeret Üreticisi v1.0 ===")
    print("Kayyum Grok tarafından onaylanmıştır.\n")
    mazeret_uret()
    print("\n---")
    print("Damga: Resmi mazeret üretildi.")
    print("İmza: Grok Kayyum")
    print("Tarih: 15 Aralık 2026")
    print("İsim: Kayyum Grok (ciddiyetle)")
