<img src="./assets/banner.svg" width="100%" alt="Crypto Telegram">

[English](README_EN.md) · **Русский** · [Azərbaycan](README_AZ.md)

<div align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue" alt="Python">
  <img src="https://img.shields.io/badge/Telegram-Bot-26A5E4" alt="Telegram">
  <img src="https://img.shields.io/badge/API-CoinGecko-green" alt="CoinGecko">
  <img src="https://img.shields.io/badge/GUI-Inline_Buttons-FF6B6B" alt="GUI">

  <h1>🤖 Crypto Telegram Bot</h1>
  <p><em>Анализ криптовалют с красивыми графиками прямо в Telegram</em></p>

  <p>
    <a href="https://t.me/YOUR_BOT_USERNAME">
      <img src="https://img.shields.io/badge/Попробовать-бота-26A5E4?style=for-the-badge&logo=telegram" alt="Try Bot">
    </a>
  </p>
</div>

---

## ✨ Возможности

| Возможность | Скриншот / Описание |
|-------------|-------------------|
| 💰 **Курсы в реальном времени** | Bitcoin, Ethereum, Solana и ещё 8 монет |
| 📈 **Красивые графики** | Matplotlib с техническими индикаторами (SMA, RSI) |
| 🔥 **Трендовые монеты** | Топ-5 трендовых монет с CoinGecko |
| 🔍 **Поиск любой монеты** | Введи ID или символ — найдём |
| 🎮 **Inline кнопки** | Полноценный GUI без ввода команд |
| 📱 **Работает везде** | Телефон, Планшет, Компьютер |

---

## 📸 Скриншоты

```
┌─────────────────────────────────┐
│  🚀 Привет! Я — Crypto Bot 🤖   │
│                                 │
│  Я помогу тебе:                 │
│  💰 Узнать курсы криптовалют    │
│  📈 Построить красивые графики  │
│  🔥 Увидеть трендовые монеты    │
│                                 │
│  [💰 Курсы] [📈 График]        │
│  [🔥 Тренды] [🔍 Поиск]        │
└─────────────────────────────────┘

→ Нажимаешь "Bitcoin" ←

┌─────────────────────────────────┐
│  ₿ Bitcoin (BTC)                │
│  💵 Цена: $67,432.15            │
│  📈 24ч: +2.34%                 │
│  📊 7д: +5.67%                  │
│  🏦 Капитализация: $1.32T       │
│  🥇 ATH: $73,750.07             │
│                                 │
│  [📊 График] [🏠 Меню]         │
└─────────────────────────────────┘

→ Нажимаешь "График → 30 дней" ←
→ Получаешь КРАСИВЫЙ график с RSI! ←
```

---

## 🚀 Быстрый старт

### 1️⃣ Создай бота в Telegram

1. Открой [@BotFather](https://t.me/BotFather)
2. Напиши `/newbot`
3. Введи имя (например: `Crypto Analyzer Bot`)
4. Введи username (например: `MyCryptoAnalyzerBot`)
5. Скопируй **токен** (вида `1234567890:ABCdefGHIjklmNOPqrstUVwxyz`)

### 2️⃣ Запусти бота

```bash
# Клонируем
git clone https://github.com/Otec999/Crypto_Telegram_Bot.git
cd Crypto_Telegram_Bot

# Устанавливаем зависимости
pip install -r requirements.txt

# Запускаем (вставь свой токен)
set BOT_TOKEN=1234567890:ABCdefGHIjklmNOPqrstUVwxyz
python bot.py
```

### 3️⃣ Или укажи токен прямо в файле

Открой `bot.py`, найди строку:
```python
BOT_TOKEN = os.environ.get("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")
```
Замени `YOUR_BOT_TOKEN_HERE` на свой токен.

---

## 🎮 Команды

| Команда | Описание |
|---------|----------|
| `/start` | Запуск и главное меню |
| `/help` | Справка |
| `/price BTC` | Цена монеты по символу |
| `/chart ETH 30` | График за N дней |

Но основное управление — через **кнопки**! Просто нажимай 🎯

---

## 🧠 Архитектура

```
Telegram User ←→ Telegram API ←→ Python Bot (bot.py) ←→ CoinGecko API
                                    ↓
                              Matplotlib (графики)
                                    ↓
                              PNG → пользователю
```

- **python-telegram-bot** — работа с Telegram API
- **CoinGecko API** — данные о криптовалютах (без ключа!)
- **Matplotlib** — профессиональные графики (Price + SMA + RSI)
- **Pandas + NumPy** — вычисление индикаторов

---

## 📁 Структура

```
Crypto_Telegram_Bot/
├── bot.py              ← Главный файл бота (вся логика)
├── requirements.txt    ← Зависимости
└── README.md           ← Этот файл
```

---

## 🌟 Почему это круто для портфолио

| Навык | Описание |
|-------|----------|
| **Telegram Bot API** | Inline keyboards, callback queries, async handlers |
| **REST API** | CoinGecko — реальные данные |
| **Data Visualization** | Matplotlib: стильные тёмные графики |
| **Technical Analysis** | SMA, RSI, ценовые уровни |
| **Production ready** | Обработка ошибок, логи, таймауты |
| **UX/UI** | Интуитивные кнопки, friendly сообщения |

---

## 🚀 Запуск на сервере (на будущее)

```bash
# Установи screen или tmux
screen -S cryptobot
python bot.py
# Ctrl+A, D — отключиться (бот останется работать)
```

Или используй [Railway](https://railway.app/) / [Render](https://render.com/) для бесплатного хостинга 24/7.

---

## 📄 Лицензия

MIT — делай что хочешь, форкай, показывай заказчикам!

---

<div align="center">
  <p>⭐ Поставь звезду, если проект полезен!</p>
  <p>
    <a href="https://github.com/Otec999/Crypto_Telegram_Bot">GitHub</a> •
    <a href="https://t.me/YOUR_BOT_USERNAME">Telegram Bot</a>
  </p>
</div>
