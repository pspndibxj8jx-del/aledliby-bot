import os
import threading
import telebot
from flask import Flask

TOKEN = "9096957803:AAHAPJzWJa_R7ctbg0_RnK26HwtvW_p13y0"
bot = telebot.TeleBot(TOKEN)

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is running"

def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

EU = [("👑 - شهرية اوروبا", 9.5, "$9.5"), ("👑 اسبوعية اوروبا", 3.5, "$3.5")]
US = [("👑 - شهرية امريكا", 9.5, "$9.5"), ("👑 اسبوعية امريكا", 3.5, "$3.5")]
TR = [("👑 - شهرية تركيا", 9.5, "$9.5"), ("👑 اسبوعية تركيا", 3.5, "$3.5")]
SY = [("👑 - شهرية سوريا", 9.5, "$9.5"), ("👑 اسبوعية سوريا", 3.5, "$3.5")]

@bot.message
