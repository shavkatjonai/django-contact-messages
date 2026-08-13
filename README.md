# Django Contact Messages

Foydalanuvchi xabarlarini SQLite ma’lumotlar bazasiga saqlaydigan va jadvalda ko‘rsatadigan Django loyiha.

## Ishga tushirish

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Brauzerda:

- Forma: http://127.0.0.1:8000/
- Xabarlar: http://127.0.0.1:8000/xabarlar

## Testlar

```bash
python manage.py test
```
