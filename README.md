# 🧽 SpongeBob Shop Bot

## Запуск

### 1. Установить зависимости
```bash
pip install -r requirements.txt
```

### 2. Запустить бота
```bash
python bot.py
```

---

## Настройка (файл bot.py, верх файла)

| Переменная      | Что это                        |
|-----------------|-------------------------------|
| `TOKEN`         | Токен от @BotFather            |
| `MANAGER_LINK`  | Ссылка на менеджера            |
| `ASSORTMENT_URL`| Ссылка на Telegraph-ассортимент|
| `CHAT_URL`      | Ссылка на чат для клиентов     |
| `REVIEWS_URL`   | Ссылка на канал с отзывами     |
| `SHOP_NAME`     | Название магазина              |
| `WORK_HOURS`    | Рабочие часы                   |

---

## Кнопки бота

- 👤 **Менеджер продаж** — ссылка на менеджера
- 📦 **Ассортимент** — ссылка на Telegraph
- 💬 **Чат для клиентов** — ссылка на чат
- ⭐ **Отзывы** — ссылка на отзывы
- 📋 **Правила** — правила магазина

---

## Запуск на сервере (systemd)

Создайте файл `/etc/systemd/system/spongebob_bot.service`:

```ini
[Unit]
Description=SpongeBob Shop Bot
After=network.target

[Service]
WorkingDirectory=/путь/к/боту
ExecStart=/usr/bin/python3 bot.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Затем:
```bash
systemctl enable spongebob_bot
systemctl start spongebob_bot
```
