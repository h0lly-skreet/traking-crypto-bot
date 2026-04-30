# Telegram Crypto Tracker Bot

A Telegram bot built with Python that provides real-time cryptocurrency prices and market sentiment analysis. 

## Features
* **Real-time Prices:** Fetches live cryptocurrency prices using the **Binance REST API**.
* **Market Sentiment:** Tracks the current "Fear & Greed Index" via the Alternative.me API.
* **Interactive UI:** Uses Telegram Inline Keyboards for seamless and user-friendly navigation.
* **Error Handling:** Implemented basic exception handling to ensure bot stability during API downtimes.

## Tech Stack
* **Language:** Python 3.x
* **Libraries:** `pyTelegramBotAPI` (telebot), `requests`
* **APIs Integration:** Binance API, Alternative.me API

## How to Run Locally

1. Clone the repository:
```bash
git clone https://github.com/h0lly-skreet/traking-crypto-bot.git
```

2. Install required dependencies:
```bash
pip install pyTelegramBotAPI requests
```

3. Setup your Telegram Bot Token:
Open tgbot.py.
Replace "YOUR_TOKEN_HERE" with your actual bot token obtained from @BotFather.

4. Run the bot:
```bash
python tgbot.py
```
