import telebot

TOKEN = "8653780878:AAE9zhsmqosusDMif1l8QEtB9s3Kly_453o"
ADMIN_ID = 8355611778

bot = telebot.TeleBot(TOKEN)

users = {}   # {user_id: username}
admin_state = {}  # admin holati

# START
@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id
    username = message.from_user.username or "yo‘q"

    users[user_id] = username

    bot.send_message(
        message.chat.id,
        "🌸 Salom!\n\nSavolingizni yozing 💌\nTez orada javob beramiz 😊"
    )

# USER MESSAGE → ADMIN
@bot.message_handler(func=lambda m: m.from_user.id != ADMIN_ID, content_types=['text'])
def user_msg(message):
    user_id = message.from_user.id
    username = message.from_user.username or "yo‘q"

    users[user_id] = username

    text = (
        "💌 Yangi xabar\n\n"
        f"👤 ID: {user_id}\n"
        f"📛 Username: @{username}\n\n"
        f"📝:\n{message.text}"
    )

    bot.send_message(ADMIN_ID, text)

    bot.reply_to(message, "✨ Xabaringiz yuborildi!")

# ADMIN PANEL
@bot.message_handler(commands=['admin'])
def admin_panel(message):
    if message.from_user.id != ADMIN_ID:
        return

    text = "⚙️ ADMIN PANEL\n\n👥 Userlar:\n"

    for uid, uname in users.items():
        text += f"\nID: {uid} | @{uname}"

    text += "\n\n✏️ Format:\n/send user_id xabar"

    bot.send_message(message.chat.id, text)

# ADMIN → USER MESSAGE SEND
@bot.message_handler(commands=['send'])
def send_user(message):
    if message.from_user.id != ADMIN_ID:
        return

    try:
        parts = message.text.split(" ", 2)
        user_id = int(parts[1])
        text = parts[2]

        bot.send_message(
            user_id,
            "💌 Admin xabari:\n\n"
            f"{text}\n\n🌸"
        )

        bot.send_message(message.chat.id, "✅ Yuborildi!")

    except:
        bot.send_message(message.chat.id, "❌ Format xato!\n/send user_id xabar")

# POLLING FAST
bot.polling(none_stop=True, interval=0, timeout=20)