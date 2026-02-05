# API Taslağı (Öneri)

## Kimlik Doğrulama
- Tüm istekler kullanıcı oturumu ile yapılır.

## Talepler
- `POST /requests` : Yeni talep oluştur.
- `GET /requests` : Talep listele (rol bazlı filtre).
- `GET /requests/:id` : Talep detayı.

## Onaylar
- `POST /requests/:id/unit-approval` : Birim yöneticisi onay/ret.
- `POST /requests/:id/admin-approval` : İdare onay/ret (birim onayı şart değil).

## Atamalar
- `POST /requests/:id/assignment` : Şoför yönetimi araç/şoför ataması.

## Yönetim
- `POST /vehicles` / `PATCH /vehicles/:id` : Süper yönetici araç yönetimi.
- `POST /drivers` / `PATCH /drivers/:id` : Süper yönetici şoför yönetimi.
- `POST /users` / `PATCH /users/:id` : Süper yönetici kullanıcı/rol yönetimi.
