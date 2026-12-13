<img src="./assets/banner.svg" width="100%" alt="Crypto Telegram">

[English](README_EN.md) · [Русский](README.md) · **Azərbaycan**

<div align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue" alt="Python">
  <img src="https://img.shields.io/badge/Telegram-Bot-26A5E4" alt="Telegram">
  <img src="https://img.shields.io/badge/API-CoinGecko-green" alt="CoinGecko">
  <img src="https://img.shields.io/badge/GUI-Inline_Buttons-FF6B6B" alt="GUI">

  <h1>🤖 Crypto Telegram Bot</h1>
  <p><em>Kriptovalyuta analizi və aydın qrafiklər birbaşa Telegram-da</em></p>

  <p>
    <a href="https://t.me/YOUR_BOT_USERNAME">
      <img src="https://img.shields.io/badge/Попробовать-бота-26A5E4?style=for-the-badge&logo=telegram" alt="Try Bot">
    </a>
  </p>
</div>

---

## ✨ İmkanlar

| İmkan | Ekran görüntüsü / təsvir |
|-------------|-------------------|
| 💰 **Canlı məzənnələr** | Bitcoin, Ethereum, Solana və daha 8 coin |
| 📈 **Aydın qrafiklər** | Texniki göstəricilərlə Matplotlib (SMA, RSI) |
| 🔥 **Trend coin-lər** | CoinGecko-dan ilk 5 trend coin |
| 🔍 **İstənilən coin-i axtarmaq** | ID və ya simvol daxil edin, bot tapacaq |
| 🎮 **Inline düymələr** | Əmr yazmadan tam GUI |
| 📱 **Hər yerdə işləyir** | Telefon, planşet və kompüter |

---

## 📸 Ekran görüntüləri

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

## 🚀 Sürətli başlanğıc

### 1️⃣ Telegram-da bot yaradın

1. [@BotFather](https://t.me/BotFather) ünvanını açın
2. `/newbot` yazın
3. Ad daxil edin (məsələn: `Crypto Analyzer Bot`)
4. İstifadəçi adı daxil edin (məsələn: `MyCryptoAnalyzerBot`)
5. **Tokeni** kopyalayın (`1234567890:ABCdefGHIjklmNOPqrstUVwxyz` şəklində olur)

### 2️⃣ Botu işə salın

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

### 3️⃣ Və ya tokeni birbaşa faylda göstərin

`bot.py` faylını açın və bu sətri tapın:
```python
BOT_TOKEN = os.environ.get("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")
```
`YOUR_BOT_TOKEN_HERE` mətnini öz tokeninizlə əvəz edin.

---

## 🎮 Əmrlər

| Əmr | Təsvir |
|---------|----------|
| `/start` | Başlatma və əsas menyu |
| `/help` | Kömək |
| `/price BTC` | Simvol üzrə coin qiyməti |
| `/chart ETH 30` | N gün üçün qrafik |

Əsas idarəetmə **düymələr** vasitəsilədir. Sadəcə basın 🎯

---

## 🧠 Arxitektura

```
Telegram User ←→ Telegram API ←→ Python Bot (bot.py) ←→ CoinGecko API
                                    ↓
                              Matplotlib (графики)
                                    ↓
                              PNG → пользователю
```

- **python-telegram-bot** — Telegram API ilə iş
- **CoinGecko API** — kriptovalyuta məlumatları (açarsız)
- **Matplotlib** — qiymət, SMA və RSI qrafikləri
- **Pandas + NumPy** — göstəricilərin hesablanması

---

## 📁 Struktur

```
Crypto_Telegram_Bot/
├── bot.py              ← Главный файл бота (вся логика)
├── requirements.txt    ← Зависимости
└── README.md           ← Этот файл
```

---

## 🌟 Bu layihə portfel üçün niyə əlverişlidir

| Bacarıq | Təsvir |
|-------|----------|
| **Telegram Bot API** | Inline keyboards, callback queries, async handlers |
| **REST API** | CoinGecko — real məlumatlar |
| **Data Visualization** | Matplotlib: səliqəli tünd qrafiklər |
| **Technical Analysis** | SMA, RSI və qiymət səviyyələri |
| **Production ready** | Xətaların işlənməsi, jurnallar və taym-autlar |
| **UX/UI** | Aydın düymələr və rahat mesajlar |

---

## 🚀 Serverdə işə salma (sonra üçün)

```bash
# Установи screen или tmux
screen -S cryptobot
python bot.py
# Ctrl+A, D — отключиться (бот останется работать)
```

Pulsuz 24/7 hostinq üçün [Railway](https://railway.app/) və ya [Render](https://render.com/) istifadə edə bilərsiniz.

---

## 📄 Lisenziya

MIT — istədiyiniz kimi istifadə edin, fork edin və sifarişçilərə göstərin.

---

<div align="center">
  <p>⭐ Layihə faydalıdırsa, ulduz qoyun!</p>
  <p>
    <a href="https://github.com/Otec999/Crypto_Telegram_Bot">GitHub</a> •
    <a href="https://t.me/YOUR_BOT_USERNAME">Telegram Bot</a>
  </p>
</div>
