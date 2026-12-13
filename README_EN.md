<img src="./assets/banner.svg" width="100%" alt="Crypto Telegram">

**English** · [Русский](README.md) · [Azərbaycan](README_AZ.md)

<div align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue" alt="Python">
  <img src="https://img.shields.io/badge/Telegram-Bot-26A5E4" alt="Telegram">
  <img src="https://img.shields.io/badge/API-CoinGecko-green" alt="CoinGecko">
  <img src="https://img.shields.io/badge/GUI-Inline_Buttons-FF6B6B" alt="GUI">

  <h1>🤖 Crypto Telegram Bot</h1>
  <p><em>Cryptocurrency analysis with clear charts, right inside Telegram</em></p>

  <p>
    <a href="https://t.me/YOUR_BOT_USERNAME">
      <img src="https://img.shields.io/badge/Попробовать-бота-26A5E4?style=for-the-badge&logo=telegram" alt="Try Bot">
    </a>
  </p>
</div>

---

## ✨ Features

| Feature | Screenshot / description |
|-------------|-------------------|
| 💰 **Live prices** | Bitcoin, Ethereum, Solana, and 8 more coins |
| 📈 **Clear charts** | Matplotlib with technical indicators (SMA, RSI) |
| 🔥 **Trending coins** | Top 5 trending coins from CoinGecko |
| 🔍 **Search any coin** | Enter an ID or a symbol and the bot will find it |
| 🎮 **Inline buttons** | A full GUI with no need to type commands |
| 📱 **Works everywhere** | Phone, tablet, and computer |

---

## 📸 Screenshots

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

## 🚀 Quick start

### 1️⃣ Create a bot in Telegram

1. Open [@BotFather](https://t.me/BotFather)
2. Send `/newbot`
3. Enter a name (for example: `Crypto Analyzer Bot`)
4. Enter a username (for example: `MyCryptoAnalyzerBot`)
5. Copy the **token** (it looks like `1234567890:ABCdefGHIjklmNOPqrstUVwxyz`)

### 2️⃣ Start the bot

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

### 3️⃣ Or put the token directly in the file

Open `bot.py` and find this line:
```python
BOT_TOKEN = os.environ.get("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")
```
Replace `YOUR_BOT_TOKEN_HERE` with your token.

---

## 🎮 Commands

| Command | Description |
|---------|----------|
| `/start` | Start the bot and open the main menu |
| `/help` | Help |
| `/price BTC` | Price of a coin by symbol |
| `/chart ETH 30` | Chart for N days |

Day-to-day use is through the **buttons**. Just tap them 🎯

---

## 🧠 Architecture

```
Telegram User ←→ Telegram API ←→ Python Bot (bot.py) ←→ CoinGecko API
                                    ↓
                              Matplotlib (графики)
                                    ↓
                              PNG → пользователю
```

- **python-telegram-bot** — Telegram API access
- **CoinGecko API** — cryptocurrency data (no API key)
- **Matplotlib** — charts with price, SMA, and RSI
- **Pandas + NumPy** — indicator calculations

---

## 📁 Structure

```
Crypto_Telegram_Bot/
├── bot.py              ← Главный файл бота (вся логика)
├── requirements.txt    ← Зависимости
└── README.md           ← Этот файл
```

---

## 🌟 Why this is a strong portfolio piece

| Skill | Description |
|-------|----------|
| **Telegram Bot API** | Inline keyboards, callback queries, async handlers |
| **REST API** | CoinGecko — real data |
| **Data Visualization** | Matplotlib: styled dark charts |
| **Technical Analysis** | SMA, RSI, and price levels |
| **Production ready** | Error handling, logs, and timeouts |
| **UX/UI** | Clear buttons and friendly messages |

---

## 🚀 Running on a server (for later)

```bash
# Установи screen или tmux
screen -S cryptobot
python bot.py
# Ctrl+A, D — отключиться (бот останется работать)
```

Or use [Railway](https://railway.app/) / [Render](https://render.com/) for free 24/7 hosting.

---

## 📄 License

MIT — use it as you like, fork it, and show it to clients.

---

<div align="center">
  <p>⭐ Star the repo if you find it useful!</p>
  <p>
    <a href="https://github.com/Otec999/Crypto_Telegram_Bot">GitHub</a> •
    <a href="https://t.me/YOUR_BOT_USERNAME">Telegram Bot</a>
  </p>
</div>
