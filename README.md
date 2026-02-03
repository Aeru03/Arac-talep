# Araç Talep ve Onay Uygulaması

Bu repo, şirket içi araç talep ve onay süreçlerini destekleyen web ve mobil uygulama için ürün/iş gereksinimlerini özetler.

## Roller
- **Kullanıcı (Talep Eden)**: Araç talebi oluşturur ve sonuç bildirimlerini alır.
- **Birim Yöneticisi**: Kendi biriminden gelen talepleri onaylar ya da reddeder.
- **İdare**: Birim onayından geçmiş talepleri nihai onay için değerlendirir.
- **Şoför Yönetimi**: İdare onayı sonrası uygun araç ve şoförü seçer, talep sahibine iletir.
- **İzleyici (Ekstra rol)**: Atanan araç ve şoför bilgilerini görüntüler; onay veya atama yapmaz.

## Temel İş Akışı
1. **Talep Oluşturma**: Kullanıcı araç talebi oluşturur.
2. **Birim Onayı**: Talep ilgili birim yöneticisinin onayına gider.
3. **İdare Onayı**: İdare, birim onayı olsun ya da olmasın talepleri onaylayabilir.
4. **Şoför Yönetimi**: Onaylı talepler araç ve şoför atamasına aktarılır.
5. **Bilgilendirme**: Talep eden kullanıcıya araç ve şoför bilgileri iletilir.
6. **İzleyici Görünümü**: İzleyiciler sadece atanmış araç ve şoför bilgisini görür.

## Platform Kapsamı
- **Web Uygulaması**: Tüm kullanıcılar için web üzerinden kullanım hedeflenir.

## Temel Kurallar
- **İdare, birim onayı olmadan da onay verebilir.**
- **İdare onayı olmadan şoför/araç ataması yapılamaz.**
- **İzleyici rolü yalnızca görüntüleme yetkisine sahiptir.**

## Notlar
- Süper yönetici, kullanıcıların atanması, araç ekleme/çıkarma ve uygulama ile ilgili tüm yönetimsel işlemlerden sorumludur.
- Yetkilendirme ve rol bazlı erişim kontrolü (RBAC) zorunludur.
- Bildirim kanalları (e-posta, uygulama içi, SMS) ayrıca netleştirilmelidir.
