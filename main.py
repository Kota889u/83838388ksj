import os
import telebot
import requests

# ===== TOKEN من Railway =====
TOKEN = os.environ.get("BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

BASE_URL = "https://worldcup26.ir"


# =====================
# START
# =====================
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "🌍 بوت كأس العالم 2026 ⚽\n\n"
        "/matches - المباريات\n"
        "/groups - المجموعات\n"
        "/continents - القارات"
    )


# =====================
# MATCHES
# =====================
@bot.message_handler(commands=['matches'])
def matches(message):
    try:
        r = requests.get(BASE_URL + "/get/games", timeout=10)
        data = r.json()

        text = "⚽ المباريات:\n\n"

        for m in data[:10]:
            home = m.get("homeTeam", {}).get("name", "?")
            away = m.get("awayTeam", {}).get("name", "?")
            hs = m.get("homeScore", "?")
            aw = m.get("awayScore", "?")

            text += f"{home} {hs}-{aw} {away}\n"

        bot.send_message(message.chat.id, text)

    except:
        bot.send_message(message.chat.id, "❌ خطأ في تحميل المباريات")


# =====================
# GROUPS
# =====================
@bot.message_handler(commands=['groups'])
def groups(message):
    try:
        r = requests.get(BASE_URL + "/get/groups", timeout=10)
        data = r.json()

        text = "📊 المجموعات:\n\n"

        for g in data:
            text += f"🔹 {g.get('group','')}\n"

            for t in g.get("standings", []):
                name = t.get("team", {}).get("name", "?")
                points = t.get("points", 0)

                text += f"- {name}: {points} pts\n"

            text += "\n"

        bot.send_message(message.chat.id, text)

    except:
        bot.send_message(message.chat.id, "❌ خطأ في المجموعات")


# =====================
# CONTINENTS
# =====================
@bot.message_handler(commands=['continents'])
def continents(message):
    try:
        r = requests.get(BASE_URL + "/get/teams", timeout=10)
        data = r.json()

        text = "🗺️ المنتخبات:\n\n"

        for t in data:
            text += f"{t.get('name','')}\n"

        bot.send_message(message.chat.id, text)

    except:
        bot.send_message(message.chat.id, "❌ خطأ في القارات")


# =====================
# RUN (IMPORTANT FOR RAILWAY)
# =====================
if __name__ == "__main__":
    print("BOT STARTED ON RAILWAY")

    bot.infinity_polling(
        timeout=30,
        long_polling_timeout=30,
        skip_pending=True
    )
