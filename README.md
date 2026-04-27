# ⚡ Bluesky Thunderbolt Execution (Lightning Fast Anti-Bot)

Bu araç, Bluesky üzerindeki yoğun bot saldırılarını ve spam yorumları durdurmak için tasarlanmış **yüksek hızlı bir savunma modülüdür.** Geleneksel tarama yöntemlerinin aksine, doğrudan bildirim kanalına sızarak saldırganları daha yorumları yayılmadan etkisiz hale getirir.

This tool is a **high-speed defense module** designed to stop heavy bot attacks and spam comments on Bluesky. Unlike traditional scanning methods, it intercepts attackers through the notification channel and neutralizes them before their comments spread.

---

## 🇹🇷 Türkçe Açıklama

### ✨ Özellikler
- **Bildirim Odaklı Yakalama:** Postun altına bakmak yerine doğrudan bildirimlerinizi tarar, bu da botu yakalama hızını artırır.
- **Anında İnfaz:** Botun yaptığı "mention" veya "reply" (cevap) bildirimini gördüğü an saniyesinde engeli basar.
- **Hata Bağışıklığı:** API hatalarından etkilenmez, hata alsa bile çalışmaya ve avlanmaya devam eder.
- **Otomatik Temizlik:** Engellenen hesabın bildirimini "okundu" işaretleyerek listenizi temiz tutar.

### 🛠️ Kurulum
1. `atproto` kütüphanesini yükleyin: `pip install atproto`
2. Kod içindeki `HANDLE` ve `APP_PASSWORD` alanlarını güncelleyin.
3. Çalıştırın ve arkanıza yaslanın.

---

## 🇺🇸 English Description

### ✨ Features
- **Notification-Based Tracking:** Instead of checking post feeds, it scans your direct notifications, significantly increasing the bot-catching speed.
- **Instant Execution:** As soon as it detects a "mention" or "reply" from a bot, it issues a block command within seconds.
- **Error Immunity:** Designed to be resilient against API errors; it continues to run and hunt even if it encounters issues.
- **Auto-Cleanup:** Automatically marks the blocked account's notification as "read" to keep your notification tab clean.

### 🛠️ Installation
1. Install the `atproto` library: `pip install atproto`
2. Update the `HANDLE` and `APP_PASSWORD` fields in the code.
3. Run it and let it handle the rest.

---

## ⚠️ Warning / Uyarı
- **TR:** Bu kod agresif bir savunma aracıdır. Sizi takip etmeyen ancak mention atan gerçek kişileri de engelleyebilir. Yoğun saldırı anlarında kullanılması önerilir.
- **EN:** This code is an aggressive defense tool. It may block real users who mention you but aren't in your circle. Recommended for use during heavy bot attacks.
