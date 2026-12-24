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
EU = [("Europe Monthly", 9.5, "$9.5"), ("Europe Weekly", 3.5, "$3.5")]
US = [("America Monthly", 9.5, "$9.5"), ("America Weekly", 3.5, "$3.5")]
TR = [("Turkey Monthly", 9.5, "$9.5"), ("Turkey Weekly", 3.5, "$3.5")]
SY = [("Syria Monthly", 9.5, "$9.5"), ("Syria Weekly", 3.5, "$3.5")]

@bot.message_handler(commands=['start'])
