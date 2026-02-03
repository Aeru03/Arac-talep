# Ürün Gereksinimleri

## Amaç
Şirket içi araç talep, onay ve atama süreçlerini tek bir web uygulaması üzerinden yönetmek.

## Roller ve Yetkiler
- **Süper Yönetici**: Kullanıcı atamaları, rol yönetimi, araç/şoför ekleme-çıkarma ve sistem ayarlarından sorumludur.
- **Kullanıcı (Talep Eden)**: Araç talebi oluşturur, durum takibi yapar.
- **Birim Yöneticisi**: Kendi biriminden gelen talepleri onaylar/ret eder.
- **İdare**: Birim onayı olsun ya da olmasın talebi onaylayabilir.
- **Şoför Yönetimi**: İdare onayı sonrası araç ve şoför ataması yapar.
- **İzleyici**: Sadece atanmış araç ve şoför bilgilerini görüntüler.

## İş Akışı (Özet)
1. Talep oluşturulur.
2. Birim yöneticisi onay/ret verir.
3. İdare onay verebilir (birim onayı şart değil).
4. Şoför yönetimi araç ve şoför atar.
5. Talep sahibine bilgilendirme yapılır.

## Temel Kurallar
- İdare onayı olmadan şoför/araç ataması yapılamaz.
- İzleyici rolü görüntüleme ile sınırlıdır.
- Tüm yetkilendirme RBAC üzerinden yürütülür.

## Platform Kapsamı
- Uygulama yalnızca web üzerinden çalışır.
