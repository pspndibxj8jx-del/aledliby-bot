import telebot
from telebot import types
import json, os, threading
from flask import Flask

app = Flask(__name__)
@app.route('/')
def home():
    return "البوت شغال!"

def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

threading.Thread(target=run_flask, daemon=True).start()

TOKEN = "9096957803:AAHAPJzWJa_R7ctbg0_RnK26HwtvW_p13y0"
ADMIN_ID = 8094611937
SHAM_CASH_CODE = "dfb35242fb4c40daefdcb48b3360dc93"

PHOTO_MAIN = "https://i.imgur.com/3ZQ3Z8X.jpeg"
PHOTO_DIAMONDS = "https://i.imgur.com/8QZQZ8X.jpeg"

bot = telebot.TeleBot(TOKEN)
balances = {}
if os.path.exists("balances.json"):
    with open("balances.json") as f: balances = json.load(f)

orders = {}
user_state = {}

def save():
    with open("balances.json","w") as f: json.dump(balances,f)
def get_bal(uid): return balances.get(str(uid),0)
def add_bal(uid,amount):
    balances[str(uid)] = get_bal(uid)+amount
    save()

DIAMONDS = [("💎 100 جوهرة - 0.95$",0.95,"100 جوهرة"),("💎 210 جوهرة - 1.91$",1.91,"210 جوهرة"),("💎 520 جوهرة - 4.75$",4.75,"520 جوهرة"),("💎 1060 جوهرة - 9.1$",9.1,"1060 جوهرة"),("💎 2180 جوهرة - 18$",18,"2180 جوهرة"),("💎 5600 جوهرة - 45$",45,"5600 جوهرة")]
EAST = [("👑 شهرية شرق - 9.7$",9.7,"شهرية شرق"),("👑 اسبوعية شرق - 2.25$",2.25,"اسبوعية شرق"),("👑 تصريح المستوى - 5$",5,"تصريح المستوى شرق")]
EU = [("👑 - شهرية اوروبا", 9.5, "$9.5"), ("👑 اسبوعية اوروبا", 3.5, "$3.5")]
