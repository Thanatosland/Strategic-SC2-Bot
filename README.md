# 🎮 Strategic SC2 AI Engine (Protoss)

StarCraft II platformu için geliştirilmiş, yüksek seviyeli stratejik karar verme ve mikro/makro yönetim motoru. Bu proje, oyunun karmaşık dinamiklerini AI tabanlı algoritmalarla yöneterek optimize edilmiş bir oyun deneyimi sunar.

## ✨ Öne Çıkan Özellikler

- **Doom Push Stratejisi:** Ordunun kritik bir kütleye (200/200 supply) ulaşana kadar defensif kalmasını ve ardından koordineli bir tam güç saldırısı başlatmasını sağlayan akıllı bekleme mekanizması.
- **Deathball Hareket Mantığı:** Birimlerin birbirinden kopmadan, yavaş birimleri bekleyerek toplu halde hareket etmesini sağlayan kümelenme algoritması.
- **Akıllı Anti-Air Önceliği:** Düşman birimlerini analiz ederek Stalker ve Archon gibi hava savunma birimlerini dinamik olarak önceliklendirme.
- **Otonom Deteksiyon:** Görünmez birimlere karşı her zaman ordunun başında bir Observer bulunduran ve onu koruyan mikro yönetim sistemi.
- **Dinamik Makro:** Chrono-boost kullanımı, Warp-Gate yönetimi ve genişleme (expansion) zamanlamasını otomatik optimize eden ekonomi motoru.

## 🚀 Teknik Altyapı

- **Dil:** Python
- **Kütüphane:** python-sc2 (SC2Py)
- **Strateji Katmanı:** Durum makineleri (State Machines) ve kural tabanlı yapay zeka.

---

## 🛠️ Mimari Görünüm

Ajan üç ana döngü üzerinde çalışır:
1. **Ekonomi Döngüsü:** Maden yönetimi ve bina inşası.
2. **Üretim Döngüsü:** Ordu kompozisyonu ve teknoloji ağacı gelişimi.
3. **Savaş Döngüsü:** Mikro yönetim, saldırı ve geri çekilme kararları.

---
*Bu repo, Nihat'ın Upwork portfolyosu için StarCraft II oyun içi yapay zeka ve otomasyon konusundaki yetkinliğini göstermek amacıyla hazırlanmıştır.*
