# @plato_bilisim Instagram yönetim kılavuzu

Bu depo, Plato Bilişim Instagram hesabının görsellerini ve yönetim kurallarını tutar. Zamanlanmış görevler her çalışmada bu dosyayı okur.

## Kaynaklar

- **İçerik takvimi (Sheet):** https://claude.ai/artifact/QntE6sGjkf2waR1uMmDgVd
  - Claude Docs: proje `c0aa3a57-baab-4bbe-bb52-3e1b8d584718`, workbook node `33dec154-2f6e`, engine `workbook`
  - Her ay bir sekme (`Aralık 2026`, `Ocak 2027` …). Sütunlar: A Tarih · B Saat · C Format · D Sütun · E Konu · F Durum · G Gönderi metni · H Görsel · I Görsel adresleri · J Instagram bağlantısı
  - Durum: Taslak → Bilgi bekleniyor → Onay bekliyor → Onaylandı → Paylaşıldı. `Beklet` = kesinlikle paylaşma.
- **Şirket profili (Doc):** https://claude.ai/artifact/Wr5GXiNTF24sj9wd9F8mpR — ürün ve hizmet bilgisi yalnızca buradan ve platobilisim.com.tr'den alınır.
- **Instagram:** Windsor.ai for Social Media bağlayıcısı, connector `instagram`, hesap `17841429488347793` (@plato_bilisim).
- **Görsel adresi kalıbı:** `https://raw.githubusercontent.com/cancerx/plato-instagram/main/<YYYY-MM>/<NN>_<konu>_<sıra>.jpg`

## Görsel üretimi

- `tools/render.py` HTML şablonlarından 1080×1350 JPEG üretir (`pip install playwright` + `python -m playwright install chromium` gerekirse). Yeni gönderiler `POSTS` sözlüğüne eklenir, mevcut stil korunur.
- Renkler: lacivert `#0B1F33`, ikinci lacivert `#12304D`, nane `#3DD9B3` (açık zeminde `#1A9E7F`), krem `#F4F1EA`. Yazı tipi Inter / Inter Display.
- Logo henüz yok; "● plato bilişim" yazısı kullanılır. Logo gelince `BRAND` değişir.
- Üretilen her görsele bakılmadan (Read ile) yüklenmez. Metin taşması, boş alan, düşük kontrast kontrol edilir.

## Yayın kuralları

- Hafta içi Pzt / Çar / Cum 10:00. Yalnızca durumu `Onaylandı` olan ve tarihi bugün olan satır paylaşılır.
- Paylaşınca F = `Paylaşıldı`, J = gönderinin permalink'i.
- Hata olursa durumu değiştirme, kullanıcıya bildir.

## Yorum ve mesaj kuralları

- Ton: sade, saygılı, "siz" diliyle. Emoji en fazla bir tane.
- Teşekkür, tebrik, basit soru → kısa, samimi yanıt.
- Fiyat, demo, teklif, teknik destek talebi → kısa yanıt + "info@platobilisim.com.tr veya +90 543 335 94 73" yönlendirmesi; kullanıcıya **potansiyel müşteri** olarak bildirilir.
- Şikâyet, olumsuz yorum, hukuki/kişisel konu → yanıt verme, kullanıcıya bildir.
- Açık spam / bot → `hide_comment` (geri alınabilir). `delete_comment` ve `delete_media` kullanılmaz.
- Fiyat, indirim, süre, garanti gibi taahhüt verilmez; sitede yazmayan bilgi uydurulmaz.
- DM'lere Instagram 24 saat kuralı nedeniyle aynı gün yanıt verilir.
