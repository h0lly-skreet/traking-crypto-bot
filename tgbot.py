from telebot import TeleBot, types
from telebot.types import InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup, ReplyKeyboardRemove
import requests

TOKEN = "YOUR_TOKEN_HERE"

CRYPTO_NAME_TO_TICKER = {
    "Bitcoin": "BTCUSDT",
    "Ethereum": "ETHUSDT",
    "Solana": "SOLUSDT",
    "BNB": "BNBUSDT",
    "XRP": "XRPUSDT",
    "Dogecoin": "DOGEUSDT",
    "Cardano": "ADAUSDT",
    "Tron": "TRXUSDT",
    "Polkadot": "DOTUSDT",
    "Polygon": "MATICUSDT"
}

bot = TeleBot(TOKEN)

def get_price(ticker):
    try: 
        res = requests.get(f"https://api.binance.com/api/v3/ticker/price?symbol={ticker}")
        return round(float(res.json()["price"]), 2)
    except:
        return "Error"
    
def get_fng():
    try:
        res = requests.get("https://api.alternative.me/fng/").json()
        return res['data'][0]['value'], res['data'][0]['value_classification']
    except:
        return None, None
    
def main_menu():
    markup = InlineKeyboardMarkup(row_width=3)
    markup.add(
        InlineKeyboardButton("Курс валют", callback_data="menu_prices"),
        InlineKeyboardButton("Індекс страху та жадібності", callback_data="menu_fng")
    )
    return markup
    
def prices_menu():
    markup = InlineKeyboardMarkup(row_width=3)
    buttons = [InlineKeyboardButton(text=name, callback_data=f"price_{name}") for name in CRYPTO_NAME_TO_TICKER.keys()]
    markup.add(*buttons)
    markup.add(InlineKeyboardButton("Назад", callback_data="main_menu"))
    return markup

@bot.message_handler(commands=["clean"])
def clean_keyboard(message):
    markup = types.ReplyKeyboardRemove()
    remove_markup = types.ReplyKeyboardRemove()

    bot.send_message(
        message.chat.id, 
        "Старе текстове меню видалено!", 
        reply_markup=remove_markup
    )
    
@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(message.chat.id, "Головне меню", reply_markup=main_menu())

@bot.callback_query_handler(func=lambda call: True)
def handler_query(call):
   
    if call.data == "main_menu":
        bot.edit_message_text("Головне меню", call.message.chat.id, call.message.message_id, reply_markup=main_menu())
            
    elif call.data == "menu_prices":
        bot.edit_message_text("Оберіть валюту", call.message.chat.id, call.message.message_id, reply_markup=prices_menu())
            
    elif call.data == "menu_fng":
        val, status = get_fng()
        # Виправили слеш, щоб не було @
        text = f"**Fear & Greed Index**\n\nПоказник: `{val}/100`\nСтан: *{status}*"
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton("Назад", callback_data="main_menu"))
        bot.edit_message_text(text, call.message.chat.id, call.message.message_id, parse_mode="Markdown", reply_markup=markup)

    elif call.data.startswith("price_"):
        name = call.data.replace("price_", '')
        price = get_price(CRYPTO_NAME_TO_TICKER[name])
        text = f" *{name}*\n Ціна: `${price}`"
        bot.edit_message_text(text, call.message.chat.id, call.message.message_id, parse_mode="Markdown", reply_markup=prices_menu())
        
bot.infinity_polling()