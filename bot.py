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
    EU=[("A",9.5,"$9.5")]
US=[("A",9.5,"$9.5")]
TR=[("A",9.5,"$9.5")]
SY=[("A",9.5,"$9.5")]

@bot.message_handler(commands=['start'])
