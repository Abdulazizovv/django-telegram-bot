
# django+telebot

BU django va telebot integratsiya qilingan birinchi telegram botimiz o'quvchilar bilan yaratgan


## Imkoniyatlar

- DJango va telegram bot bitta bazadan foydalanadi
- ORM dan foydalanish mumkin
- Admin panel

## Loyihani ishga tushirish

githubdan yuklab olish

```bash
  git clone https://github.com/abdulazizovv/django-telegram-bot.git
```
    
loyiha katalogiga kiriladi

```bash
  cd django-telegram-bot
```

virtual muhit yaratiladi va aktivatsiya qilinadi

```bash
  python -m venv venv
```

windowsda aktivatsiya qilish:

```bash
  source venv/Scripts/activate
```
Linuxda:
```bash
  source venv/bin/activate
```
Kerakli packagelarni o'rnatamiz
```bash
  pip install -r requirements.txt
```

migratsiyalarni amalga oshiramiz
```bash
  python manage.py migrate
```

serverni ishga tushiramiz
```bash
  python manage.py runserver
```

botni ishga tushirish
```bash
  python manage.py bot
```

