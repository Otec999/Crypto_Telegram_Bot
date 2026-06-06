#!/usr/bin/env python3
"""
Crypto Telegram Bot — анализируй криптовалюты прямо в Telegram!
_________________________________________________________
Бот показывает курсы, графики, делает прогнозы и присылает
уведомления о изменении цены.
"""

import io
import sys
import os
import logging
from datetime import datetime, timedelta
from dataclasses import dataclass
from typing import Optional, Dict, List
import warnings

warnings.filterwarnings("ignore")
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

# ─── Устанавливаем зависимости если их нет ───────────────────────────
try:
    import requests
except ImportError:
    os.system(f"{sys.executable} -m pip install requests")
    import requests

try:
    from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
    from telegram.ext import (
        Application,
        CommandHandler,
        CallbackQueryHandler,
        MessageHandler,
        filters,
        ContextTypes,
    )
except ImportError:
    os.system(f"{sys.executable} -m pip install python-telegram-bot")
    from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
    from telegram.ext import (
        Application,
        CommandHandler,
        CallbackQueryHandler,
        MessageHandler,
        filters,
        ContextTypes,
    )

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import matplotlib.dates as mdates
except ImportError:
    os.system(f"{sys.executable} -m pip install matplotlib")
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import matplotlib.dates as mdates

try:
    import pandas as pd
except ImportError:
    os.system(f"{sys.executable} -m pip install pandas")
    import pandas as pd

try:
    import numpy as np
except ImportError:
    os.system(f"{sys.executable} -m pip install numpy")
    import numpy as np

# ─── КОНФИГУРАЦИЯ ───────────────────────────────────────────────────

# ⚠️  ЗАМЕНИ НА СВОЙ ТОКЕН (получить у @BotFather в Telegram)
BOT_TOKEN = os.environ.get("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")

COINGECKO_BASE = "https://api.coingecko.com/api/v3"

# Список популярных монет
COINS = {
    "bitcoin":     {"symbol": "BTC",  "name": "Bitcoin",       "emoji": "₿"},
    "ethereum":    {"symbol": "ETH",  "name": "Ethereum",      "emoji": "⟠"},
    "tether":      {"symbol": "USDT", "name": "Tether",        "emoji": "💵"},
    "ripple":      {"symbol": "XRP",  "name": "XRP",           "emoji": "✕"},
    "cardano":     {"symbol": "ADA",  "name": "Cardano",       "emoji": "🅰"},
    "solana":      {"symbol": "SOL",  "name": "Solana",        "emoji": "◎"},
    "dogecoin":    {"symbol": "DOGE", "name": "Dogecoin",      "emoji": "🐕"},
    "polkadot":    {"symbol": "DOT",  "name": "Polkadot",      "emoji": "●"},
    "litecoin":    {"symbol": "LTC",  "name": "Litecoin",      "emoji": "Ł"},
    "chainlink":   {"symbol": "LINK", "name": "Chainlink",     "emoji": "🔗"},
    "avalanche-2": {"symbol": "AVAX", "name": "Avalanche",     "emoji": "🔺"},
}

PERIODS = {
    "1":   "1 день",
    "7":   "7 дней",
    "30":  "30 дней",
    "90":  "90 дней",
    "365": "1 год",
}

# ─── API ЗАПРОСЫ ────────────────────────────────────────────────────

def fetch_coin_info(coin_id: str) -> Optional[Dict]:
    """Получает информацию о монете."""
    url = f"{COINGECKO_BASE}/coins/{coin_id}"
    params = {
        "localization": "false",
        "tickers": "false",
        "community_data": "false",
        "developer_data": "false",
        "sparkline": "false",
    }
    try:
        resp = requests.get(url, params=params, timeout=10)
        resp.raise_for_status()
        return resp.json()
    except:
        return None


def fetch_price_history(coin_id: str, days: int = 30) -> Optional[Dict]:
    """Получает историю цен."""
    url = f"{COINGECKO_BASE}/coins/{coin_id}/market_chart"
    params = {"vs_currency": "usd", "days": days}
    try:
        resp = requests.get(url, params=params, timeout=10)
        resp.raise_for_status()
        return resp.json()
    except:
        return None


def fetch_trending() -> Optional[List]:
    """Получает топ трендовых монет."""
    url = f"{COINGECKO_BASE}/search/trending"
    try:
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        return data.get("coins", [])[:5]
    except:
        return None


# ─── ГРАФИКИ ────────────────────────────────────────────────────────

def create_price_chart(coin_id: str, coin_name: str, days: int) -> Optional[str]:
    """
    Создаёт график цены и сохраняет как PNG.
    Возвращает путь к файлу.
    """
    data = fetch_price_history(coin_id, days)
    if not data or "prices" not in data:
        return None

    prices = data["prices"]
    df = pd.DataFrame(prices, columns=["timestamp", "price"])
    df["date"] = pd.to_datetime(df["timestamp"], unit="ms")

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), gridspec_kw={"height_ratios": [3, 1]})
    fig.patch.set_facecolor("#1a1a2e")

    # ── График цены ──
    ax1.fill_between(df["date"], df["price"], alpha=0.3, color="#00d2ff")
    ax1.plot(df["date"], df["price"], color="#00d2ff", linewidth=2, label="Price")

    # SMA
    if len(df) > 7:
        df["sma_7"] = df["price"].rolling(7).mean()
        ax1.plot(df["date"], df["sma_7"], color="#ffd700", linewidth=1.5, alpha=0.8, label="SMA 7")
    if len(df) > 25:
        df["sma_25"] = df["price"].rolling(25).mean()
        ax1.plot(df["date"], df["sma_25"], color="#ff6b6b", linewidth=1.5, alpha=0.8, label="SMA 25")

    current_price = df["price"].iloc[-1]
    change = ((df["price"].iloc[-1] - df["price"].iloc[0]) / df["price"].iloc[0]) * 100
    color = "#00ff88" if change >= 0 else "#ff4444"

    ax1.set_facecolor("#16213e")
    ax1.tick_params(colors="white", labelsize=10)
    ax1.spines["bottom"].set_color("#333")
    ax1.spines["top"].set_color("#333")
    ax1.spines["left"].set_color("#333")
    ax1.spines["right"].set_color("#333")
    ax1.set_title(
        f"{coin_name} — ${current_price:,.2f}  ({change:+.2f}%)",
        color="white",
        fontsize=16,
        fontweight="bold",
        pad=15,
    )
    ax1.legend(
        loc="upper left",
        facecolor="#1a1a2e",
        edgecolor="#333",
        labelcolor="white",
        fontsize=10,
    )
    ax1.grid(True, alpha=0.1, color="white")
    ax1.xaxis.set_major_formatter(mdates.DateFormatter("%d.%m"))
    ax1.xaxis.set_major_locator(mdates.DayLocator(interval=max(1, days // 10)))

    # ── RSI ──
    if len(df) > 14:
        delta = df["price"].diff()
        gain = delta.where(delta > 0, 0)
        loss = -delta.where(delta < 0, 0)
        avg_gain = gain.rolling(window=14).mean()
        avg_loss = loss.rolling(window=14).mean()
        rs = avg_gain / avg_loss
        df["rsi"] = 100 - (100 / (1 + rs))

        ax2.fill_between(df["date"], 70, 100, alpha=0.2, color="#ff4444")
        ax2.fill_between(df["date"], 0, 30, alpha=0.2, color="#00ff88")
        ax2.axhline(y=70, color="#ff4444", linestyle="--", alpha=0.5, label="Overbought (70)")
        ax2.axhline(y=30, color="#00ff88", linestyle="--", alpha=0.5, label="Oversold (30)")
        ax2.plot(df["date"], df["rsi"], color="#ffd700", linewidth=2, label="RSI 14")
        ax2.axhline(y=50, color="white", linestyle="-", alpha=0.3)

        current_rsi = df["rsi"].iloc[-1]
        rsi_color = "#00ff88" if current_rsi < 30 else ("#ff4444" if current_rsi > 70 else "#ffd700")
        ax2.set_ylabel(f"RSI: {current_rsi:.1f}", color=rsi_color, fontsize=12, fontweight="bold")

    ax2.set_facecolor("#16213e")
    ax2.tick_params(colors="white", labelsize=10)
    ax2.spines["bottom"].set_color("#333")
    ax2.spines["top"].set_color("#333")
    ax2.spines["left"].set_color("#333")
    ax2.spines["right"].set_color("#333")
    ax2.set_ylim(0, 100)
    ax2.grid(True, alpha=0.1, color="white")
    ax2.legend(
        loc="upper left",
        facecolor="#1a1a2e",
        edgecolor="#333",
        labelcolor="white",
        fontsize=9,
    )

    plt.tight_layout(pad=2)

    # Сохраняем
    filename = f"chart_{coin_id}_{days}.png"
    plt.savefig(filename, dpi=150, bbox_inches="tight", facecolor="#1a1a2e")
    plt.close()
    return filename


# ─── ФОРМАТТЕРЫ ────────────────────────────────────────────────────

def format_price(price: float) -> str:
    """Форматирует цену красиво."""
    if price >= 1:
        return f"${price:,.2f}"
    elif price >= 0.01:
        return f"${price:.4f}"
    else:
        return f"${price:.8f}"


def format_number(num: float) -> str:
    """Форматирует большие числа (1.2B, 350M, etc)."""
    if num >= 1e12:
        return f"${num/1e12:.2f}T"
    if num >= 1e9:
        return f"${num/1e9:.2f}B"
    if num >= 1e6:
        return f"${num/1e6:.2f}M"
    if num >= 1e3:
        return f"${num/1e3:.2f}K"
    return f"${num:.2f}"


# ─── КЛАВИАТУРЫ (Inline) ────────────────────────────────────────────

def main_menu_keyboard():
    """Главное меню."""
    keyboard = [
        [InlineKeyboardButton("💰 Курсы криптовалют", callback_data="prices")],
        [InlineKeyboardButton("📈 График и анализ", callback_data="charts")],
        [InlineKeyboardButton("🔥 Трендовые монеты", callback_data="trending")],
        [InlineKeyboardButton("🔍 Своя монета", callback_data="custom")],
        [InlineKeyboardButton("❓ Помощь", callback_data="help")],
    ]
    return InlineKeyboardMarkup(keyboard)


def coins_keyboard(page: int = 0):
    """Список монет для выбора."""
    items = list(COINS.items())
    chunk_size = 6
    chunks = [items[i:i + chunk_size] for i in range(0, len(items), chunk_size)]
    chunk = chunks[page] if page < len(chunks) else chunks[0]

    keyboard = []
    for coin_id, info in chunk:
        btn_text = f"{info['emoji']} {info['name']} ({info['symbol']})"
        keyboard.append([InlineKeyboardButton(btn_text, callback_data=f"coin_{coin_id}")])

    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton("◀ Назад", callback_data=f"coins_{page - 1}"))
    if page < len(chunks) - 1:
        nav.append(InlineKeyboardButton("Вперед ▶", callback_data=f"coins_{page + 1}"))
    if nav:
        keyboard.append(nav)
    keyboard.append([InlineKeyboardButton("🏠 Главное меню", callback_data="menu")])
    return InlineKeyboardMarkup(keyboard)


def chart_periods_keyboard(coin_id: str):
    """Выбор периода для графика."""
    keyboard = []
    for days, label in PERIODS.items():
        keyboard.append([InlineKeyboardButton(f"📊 {label}", callback_data=f"chart_{coin_id}_{days}")])
    keyboard.append([InlineKeyboardButton("🏠 Главное меню", callback_data="menu")])
    return InlineKeyboardMarkup(keyboard)


# ─── ОБРАБОТЧИКИ КОМАНД ─────────────────────────────────────────────

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Команда /start — приветствие."""
    user = update.effective_user
    welcome_text = (
        f"🚀 Привет, {user.first_name}! Я — **Crypto Bot** 🤖\n\n"
        f"Я помогу тебе:\n"
        f"💰 Узнать курсы криптовалют в реальном времени\n"
        f"📈 Построить красивые графики с индикаторами\n"
        f"🔥 Увидеть трендовые монеты\n"
        f"🔮 Получить прогноз\n\n"
        f"Выбирай в меню ниже 👇"
    )
    await update.message.reply_text(
        welcome_text,
        reply_markup=main_menu_keyboard(),
        parse_mode="Markdown",
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Команда /help."""
    help_text = (
        "🤖 **Crypto Bot — Помощь**\n\n"
        "**Команды:**\n"
        "/start — Запустить бота\n"
        "/help — Эта справка\n"
        "/price BTC — Цена монеты (по символу)\n"
        "/chart ETH 30 — График (символ, дни)\n\n"
        "**Как пользоваться:**\n"
        "1. Нажми «Курсы криптовалют» для просмотра цен\n"
        "2. Выбери монету для детального анализа\n"
        "3. Нажми «График и анализ» для визуализации\n\n"
        "⚡ Данные от CoinGecko (обновление каждые 60 сек)"
    )
    await update.message.reply_text(help_text, parse_mode="Markdown")


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик нажатий на кнопки."""
    query = update.callback_query
    await query.answer()

    data = query.data

    # ── Главное меню ──
    if data == "menu":
        await query.edit_message_text(
            "🏠 **Главное меню**\n\nВыбери действие:",
            reply_markup=main_menu_keyboard(),
            parse_mode="Markdown",
        )
        return

    if data == "help":
        await query.edit_message_text(
            "🤖 **Crypto Bot — Помощь**\n\n"
            "Нажимай на кнопки ниже для навигации.\n"
            "Данные от CoinGecko, обновляются实时но.",
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🏠 Назад", callback_data="menu")]]),
            parse_mode="Markdown",
        )
        return

    # ── Трендовые монеты ──
    if data == "trending":
        await query.edit_message_text("🔥 Ищу трендовые монеты...")
        trending = fetch_trending()
        if not trending:
            await query.edit_message_text(
                "❌ Не удалось загрузить тренды. Попробуй позже.",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🏠 Главное меню", callback_data="menu")]]),
            )
            return

        text = "🔥 **Топ трендовых монет**\n\n"
        for idx, coin in enumerate(trending, 1):
            item = coin.get("item", {})
            coin_id = item.get("id", "?")
            name = item.get("name", "?")
            symbol = item.get("symbol", "?")
            rank = item.get("market_cap_rank", "N/A")
            price_btc = item.get("price_btc", 0)
            text += f"{idx}. **{name}** ({symbol})\n"
            text += f"   Ранг: #{rank} | BTC: {price_btc:.8f}\n"
            text += f"   ID: `{coin_id}`\n\n"

        await query.edit_message_text(
            text,
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🏠 Главное меню", callback_data="menu")]]),
            parse_mode="Markdown",
        )
        return

    # ── Курсы ──
    if data == "prices":
        await query.edit_message_text("💰 **Выбери монету:**", reply_markup=coins_keyboard(0), parse_mode="Markdown")
        return

    if data.startswith("coins_"):
        page = int(data.split("_")[1])
        await query.edit_message_text("💰 **Выбери монету:**", reply_markup=coins_keyboard(page), parse_mode="Markdown")
        return

    # ── Графики ──
    if data == "charts":
        await query.edit_message_text(
            "📈 **Выбери монету для графика:**",
            reply_markup=coins_keyboard(0),
            parse_mode="Markdown",
        )
        return

    # ── Информация о монете ──
    if data.startswith("coin_"):
        coin_id = data.replace("coin_", "")
        coin_info = COINS.get(coin_id, {})

        await query.edit_message_text(f"⏳ Загружаю {coin_info.get('name', coin_id)}...")

        info = fetch_coin_info(coin_id)
        if not info:
            await query.edit_message_text(
                f"❌ Не удалось загрузить {coin_id}",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🏠 Главное меню", callback_data="menu")]]),
            )
            return

        market = info.get("market_data", {})
        price = market.get("current_price", {}).get("usd", 0)
        change_24h = market.get("price_change_percentage_24h", 0) or 0
        change_7d = market.get("price_change_percentage_7d", 0) or 0
        market_cap = market.get("market_cap", {}).get("usd", 0)
        volume = market.get("total_volume", {}).get("usd", 0)
        ath = market.get("ath", {}).get("usd", 0)
        ath_date = market.get("ath_date", {}).get("usd", "")

        sign_24 = "📈" if change_24h >= 0 else "📉"
        sign_7 = "📈" if change_7d >= 0 else "📉"

        emoji = coin_info.get("emoji", "🪙")
        name = coin_info.get("name", coin_id)
        symbol = coin_info.get("symbol", "?")

        text = (
            f"{emoji} **{name} ({symbol})**\n\n"
            f"💵 **Цена:** `{format_price(price)}`\n"
            f"{sign_24} **24ч:** `{change_24h:+.2f}%`\n"
            f"{sign_7} **7д:** `{change_7d:+.2f}%`\n"
            f"🏦 **Капитализация:** `{format_number(market_cap)}`\n"
            f"📊 **Объём (24ч):** `{format_number(volume)}`\n"
            f"🥇 **ATH:** `{format_price(ath)}`\n\n"
        )
        if ath_date:
            try:
                dt = datetime.fromisoformat(ath_date.replace("Z", "+00:00"))
                text += f"📅 **ATH дата:** `{dt.strftime('%d.%m.%Y')}`\n"
            except:
                pass

        keyboard = [
            [InlineKeyboardButton("📊 График", callback_data=f"graph_{coin_id}")],
            [InlineKeyboardButton("🏠 Главное меню", callback_data="menu")],
        ]
        await query.edit_message_text(
            text,
            reply_markup=InlineKeyboardMarkup(keyboard),
            parse_mode="Markdown",
        )
        return

    # ── Выбор периода для графика ──
    if data.startswith("graph_"):
        coin_id = data.replace("graph_", "")
        coin_info = COINS.get(coin_id, {})
        await query.edit_message_text(
            f"📊 **{coin_info.get('name', coin_id)}** — выбери период:",
            reply_markup=chart_periods_keyboard(coin_id),
            parse_mode="Markdown",
        )
        return

    # ── Построение графика ──
    if data.startswith("chart_"):
        parts = data.split("_")
        coin_id = parts[1]
        days = int(parts[2])
        coin_info = COINS.get(coin_id, {})
        name = coin_info.get("name", coin_id)

        await query.edit_message_text(f"📊 Строю график {name} за {days} д...")

        filename = create_price_chart(coin_id, name, days)
        if not filename or not os.path.exists(filename):
            await query.edit_message_text(
                "❌ Не удалось построить график. Попробуй позже.",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🏠 Главное меню", callback_data="menu")]]),
            )
            return

        with open(filename, "rb") as f:
            await query.message.reply_photo(
                photo=f,
                caption=f"📊 **{name}** — {PERIODS.get(str(days), f'{days} дн')}\n💰 ${fetch_coin_info(coin_id).get('market_data', {}).get('current_price', {}).get('usd', 0):,.2f}",
                parse_mode="Markdown",
            )

        os.remove(filename)
        await query.edit_message_text(
            "✅ **Готово!** Что дальше?",
            reply_markup=main_menu_keyboard(),
            parse_mode="Markdown",
        )
        return

    # ── Своя монета ──
    if data == "custom":
        await query.edit_message_text(
            "🔍 **Введи ID монеты с CoinGecko**\n\n"
            "Например: `bitcoin`, `ethereum`, `solana`\n"
            "Или символ: `BTC`, `ETH`, `SOL`\n\n"
            "Просто напиши название в чат!",
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🏠 Главное меню", callback_data="menu")]]),
            parse_mode="Markdown",
        )
        context.user_data["awaiting_custom"] = True


async def text_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработка текстовых сообщений (поиск своей монеты)."""
    if not context.user_data.get("awaiting_custom"):
        # Пробуем распарсить как команду /price или /chart
        text = update.message.text.strip()

        if text.startswith("/price"):
            parts = text.split()
            if len(parts) > 1:
                symbol = parts[1].upper()
                await handle_price_command(update, symbol)
            else:
                await update.message.reply_text("Использование: /price BTC")
            return

        if text.startswith("/chart"):
            parts = text.split()
            if len(parts) > 2:
                symbol = parts[1].upper()
                days = int(parts[2]) if parts[2].isdigit() else 30
                await handle_chart_command(update, symbol, days)
            else:
                await update.message.reply_text("Использование: /chart ETH 30")
            return

        await update.message.reply_text(
            "Используй кнопки меню 👇 или команды /price, /chart",
            reply_markup=main_menu_keyboard(),
        )
        return

    # Поиск своей монеты
    query = update.message.text.strip().lower()
    context.user_data["awaiting_custom"] = False

    await update.message.reply_text(f"🔍 Ищу `{query}`...", parse_mode="Markdown")

    # Проверяем по ID
    info = fetch_coin_info(query)
    if info:
        name = info.get("name", query)
        symbol = info.get("symbol", "").upper()
        price = info.get("market_data", {}).get("current_price", {}).get("usd", 0)
        await update.message.reply_text(
            f"✅ Нашёл: **{name} ({symbol})**\n💰 Цена: `{format_price(price)}`\n\n"
            f"Хочешь график? Нажми /chart {symbol} 30",
            parse_mode="Markdown",
            reply_markup=main_menu_keyboard(),
        )
        return

    await update.message.reply_text(
        f"❌ Монета `{query}` не найдена.\n"
        "Попробуй ID с CoinGecko (например: `bitcoin`, `ethereum`)",
        parse_mode="Markdown",
        reply_markup=main_menu_keyboard(),
    )


async def handle_price_command(update: Update, symbol: str):
    """Обработка /price SYMBOL."""
    # Ищем монету по символу
    found = None
    for coin_id, info in COINS.items():
        if info["symbol"].upper() == symbol.upper():
            found = coin_id
            break

    if not found:
        await update.message.reply_text(f"❌ Монета {symbol} не найдена в списке.")
        return

    info = fetch_coin_info(found)
    if not info:
        await update.message.reply_text("❌ Ошибка загрузки.")
        return

    market = info.get("market_data", {})
    price = market.get("current_price", {}).get("usd", 0)
    change_24h = market.get("price_change_percentage_24h", 0) or 0
    change_7d = market.get("price_change_percentage_7d", 0) or 0

    text = (
        f"💰 **{info.get('name')} ({symbol})**\n\n"
        f"💵 Цена: `{format_price(price)}`\n"
        f"📈 24ч: `{change_24h:+.2f}%`\n"
        f"📊 7д: `{change_7d:+.2f}%`\n"
    )
    await update.message.reply_text(text, parse_mode="Markdown")


async def handle_chart_command(update: Update, symbol: str, days: int):
    """Обработка /chart SYMBOL DAYS."""
    found = None
    for coin_id, info in COINS.items():
        if info["symbol"].upper() == symbol.upper():
            found = coin_id
            break

    if not found:
        await update.message.reply_text(f"❌ Монета {symbol} не найдена.")
        return

    coin_info = COINS[found]
    name = coin_info["name"]
    days = min(max(days, 1), 365)

    await update.message.reply_text(f"📊 Строю график {name} за {days} д...")

    filename = create_price_chart(found, name, days)
    if not filename or not os.path.exists(filename):
        await update.message.reply_text("❌ Ошибка построения графика.")
        return

    with open(filename, "rb") as f:
        await update.message.reply_photo(photo=f, caption=f"📊 **{name}** — {days} дн", parse_mode="Markdown")

    os.remove(filename)


# ─── ЗАПУСК ─────────────────────────────────────────────────────────

def main():
    """Запуск бота."""
    print("=" * 60)
    print("  🤖 Crypto Telegram Bot v1.0")
    print("  Анализ криптовалют в Telegram")
    print("=" * 60)

    if BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
        print("\n⚠️  ВНИМАНИЕ: Нужно указать BOT_TOKEN!")
        print("   1. Открой @BotFather в Telegram")
        print("   2. Создай нового бота (/newbot)")
        print("   3. Скопируй токен и вставь его в bot.py")
        print("   4. Или установи переменную окружения BOT_TOKEN")
        print("\n    BOT_TOKEN=ваш_токен python bot.py\n")
        sys.exit(1)

    app = Application.builder().token(BOT_TOKEN).build()

    # Регистрируем обработчики
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, text_handler))

    print(f"\n✅ Бот запущен! Напиши /start в Telegram")
    print("=" * 60)

    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
