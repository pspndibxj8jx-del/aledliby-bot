import telebot
from telebot import types
import json, os

TOKEN = "حط_التوكن_هون"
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
EU = [("👑 شهرية اوروبا - 9.5$",9.5,"شهرية اوروبا"),("👑 اسبوعية اوروبا - 2.4$",2.4,"اسبوعية اوروبا"),("👑 اسبوعية مخففة - 0.41$",0.41,"اسبوعية مخففة اوروبا")]

def main_menu(uid):
    m = types.InlineKeyboardMarkup(row_width=1)
    m.add(types.InlineKeyboardButton("🔥 فري فاير",callback_data="freefire"),
          types.InlineKeyboardButton("🎯 ببجي - قريبا ⏳",callback_data="pubg"),
          types.InlineKeyboardButton(f"💰 رصيدي: {get_bal(uid)}$",callback_data="my_balance"),
          types.InlineKeyboardButton("💳 شحن رصيد",callback_data="deposit"))
    return m

@bot.message_handler(commands=['start'])
def start(message):
    try:
        bot.send_photo(message.chat.id, PHOTO_MAIN, caption=f"اهلا فيك بمتجر الإدلبي 💎\nرصيدك: {get_bal(message.from_user.id)}$\nاختار من القائمة:", reply_markup=main_menu(message.from_user.id))
    except:
        bot.send_message(message.chat.id, f"اهلا فيك بمتجر الإدلبي 💎\nرصيدك: {get_bal(message.from_user.id)}$", reply_markup=main_menu(message.from_user.id))

@bot.callback_query_handler(func=lambda c: True)
def cb(call):
    uid = call.from_user.id
    d = call.data
    if d == "back_start":
        bot.edit_message_text(f"اهلا فيك بمتجر الإدلبي 💎\nرصيدك: {get_bal(uid)}$",call.message.chat.id,call.message.message_id,reply_markup=main_menu(uid)); return
    if d == "freefire":
        m = types.InlineKeyboardMarkup(row_width=1)
        m.add(types.InlineKeyboardButton("💎 جواهر - بالايدي",callback_data="ff_diamonds_id"),
              types.InlineKeyboardButton("💎 جواهر - داخل الحساب",callback_data="ff_diamonds_inside"),
              types.InlineKeyboardButton("👑 عضويات الشرق",callback_data="membership_east"),
              types.InlineKeyboardButton("👑 عضويات اوروبا",callback_data="membership_eu"),
              types.InlineKeyboardButton("🔙 رجوع",callback_data="back_start"))
        bot.send_photo(call.message.chat.id, PHOTO_DIAMONDS, caption="🔥 فري فاير - اختار القسم:", reply_markup=m); return
    if d == "pubg":
        bot.answer_callback_query(call.id,"ببجي قريبا... ⏳"); return
    if d == "my_balance":
        bot.answer_callback_query(call.id,f"رصيدك: {get_bal(uid)}$"); return
    if d in ["ff_diamonds_id","ff_diamonds_inside","membership_east","membership_eu"]:
        if d=="ff_diamonds_id": items,kind=DIAMONDS,"جواهر بالايدي"
        elif d=="ff_diamonds_inside": items,kind=DIAMONDS,"جواهر داخل الحساب"
        elif d=="membership_east": items,kind=EAST,"عضوية شرق"
        else: items,kind=EU,"عضوية اوروبا"
        m = types.InlineKeyboardMarkup(row_width=1)
        for label,price,name in items:
            m.add(types.InlineKeyboardButton(label,callback_data=f"buy:{kind}:{price}:{name}"))
        m.add(types.InlineKeyboardButton("🔙 رجوع",callback_data="freefire"))
        bot.send_message(call.message.chat.id,f"اختار الباقة - {kind}:",reply_markup=m); return
    if d.startswith("buy:"):
        _,kind,price,name = d.split(":",3)
        user_state[uid]={"kind":kind,"price":float(price),"name":name,"step":"ask_id"}
        bot.send_message(call.message.chat.id,f"اخترت: {name} - {price}$\n\nابعت ايدي الحساب او الايميل + كلمة السر اذا داخل الحساب:"); return
    if d=="deposit":
        user_state[uid]={"step":"deposit_amount"}
        bot.send_message(call.message.chat.id,"💳 شحن رصيد\nاقل مبلغ 0.5$\nابعت المبلغ، مثلا: 10"); return
    if d.startswith("approve_") or d.startswith("reject_"):
        action,otype,oid = d.split("_")
        o = orders.get(oid)
        if not o: return
        cid=o["uid"]
        if action=="approve":
            if otype=="deposit":
                add_bal(cid,o["amount"])
                bot.send_message(cid,f"✅ تم قبول ايداعك\nانضاف: {o['amount']}$\nرصيدك: {get_bal(cid)}$")
                bot.edit_message_text(f"✅ تم قبول ايداع {o['amount']}$",call.message.chat.id,call.message.message_id)
            else:
                bot.send_message(cid,f"✅ تم قبول طلبك\n{o['name']} - {o['price']}$\nرح يتم الشحن قريبا.")
                bot.edit_message_text(f"✅ تم قبول طلب {o['name']}",call.message.chat.id,call.message.message_id)
        else:
            bot.send_message(cid,f"❌ تم رفض طلبك\nتأكد من رقم التحويل وحاول مرة تانية.")
            bot.edit_message_text("❌ تم رفض الطلب",call.message.chat.id,call.message.message_id)
        del orders[oid]; return

@bot.message_handler(func=lambda m: True)
def txt(message):
    uid=message.from_user.id; text=message.text.strip(); st=user_state.get(uid)
    if not st: return
    if st.get("step")=="deposit_amount":
        try: amount=float(text)
        except: bot.send_message(message.chat.id,"ابعت رقم بس، مثلا: 10"); return
        if amount<0.5: bot.send_message(message.chat.id,"اقل مبلغ 0.5$"); return
        user_state[uid]={"step":"deposit_transfer","amount":amount}
        bot.send_message(message.chat.id,f"حول {amount}$ على شام كاش:\nالكود: {SHAM_CASH_CODE}\n\nبعد التحويل ابعت: رقم التحويل + المبلغ\nمثال: 123456789 - {amount}"); return
    if st.get("step")=="deposit_transfer":
        oid=str(len(orders)+1)+str(uid)[-4:]
        orders[oid]={"uid":uid,"amount":st["amount"],"transfer":text}
        m=types.InlineKeyboardMarkup(); m.add(types.InlineKeyboardButton("✅ قبول",callback_data=f"approve_deposit_{oid}"),types.InlineKeyboardButton("❌ رفض",callback_data=f"reject_deposit_{oid}"))
        bot.send_message(ADMIN_ID,f"💰 طلب ايداع\nالزبون: {uid} - @{message.from_user.username}\nالمبلغ: {st['amount']}$\nرقم التحويل: {text}",reply_markup=m)
        bot.send_message(message.chat.id,"✅ وصل طلب الايداع، بانتظار القبول..."); user_state.pop(uid,None); return
    if st.get("step")=="ask_id":
        st["game_id"]=text; st["step"]="ask_transfer"
        bot.send_message(message.chat.id,f"تمام ✅\nحول {st['price']}$ على شام كاش:\nالكود: {SHAM_CASH_CODE}\n\nابعت: رقم التحويل + المبلغ\nمثال: 123456789 - {st['price']}"); return
    if st.get("step")=="ask_transfer":
        oid=str(len(orders)+1)+str(uid)[-4:]
        orders[oid]={"uid":uid,"name":st["name"],"price":st["price"],"game_id":st["game_id"],"transfer":text}
        m=types.InlineKeyboardMarkup(); m.add(types.InlineKeyboardButton("✅ قبول",callback_data=f"approve_order_{oid}"),types.InlineKeyboardButton("❌ رفض",callback_data=f"reject_order_{oid}"))
        bot.send_message(ADMIN_ID,f"🛒 طلب جديد\nالزبون: {uid} - @{message.from_user.username}\nالمنتج: {st['name']} - {st['kind']}\nالسعر: {st['price']}$\nالايدي: {st['game_id']}\nرقم التحويل: {text}",reply_markup=m)
        bot.send_message(message.chat.id,"✅ وصل طلبك، بانتظار القبول..."); user_state.pop(uid,None); return

print("البوت شغال...")
bot.infinity_polling()
