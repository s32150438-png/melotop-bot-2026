import os
import telebot
import json
import urllib.parse
import urllib.request

BOT_TOKEN = os.environ.get("BOT_TOKEN")

bot = telebot.TeleBot(BOT_TOKEN)


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "🎵 Salom! MeloTop botiga xush kelibsiz!\n\n"
        "Qo‘shiq nomini yozing, men uni qidirib beraman."
    )


@bot.message_handler(func=lambda message: True)
def search_music(message):
    query = urllib.parse.quote(message.text)

    url = (
        "https://itunes.apple.com/search?"
        f"term={query}&entity=song&limit=5"
    )

    try:
        with urllib.request.urlopen(url, timeout=15) as response:
            data = json.loads(response.read().decode("utf-8"))

        if data["resultCount"] == 0:
            bot.reply_to(message, "😕 Qo‘shiq topilmadi.")
            return

        for song in data["results"]:
            name = song.get("trackName", "Noma'lum")
            artist = song.get("artistName", "Noma'lum")
            link = song.get("trackViewUrl", "")

            text = (
                f"🎵 {name}\n"
                f"👤 Ijrochi: {artist}\n"
                f"🔗 {link}"
            )

            bot.send_message(message.chat.id, text)

    except Exception:
        bot.reply_to(message, "Xatolik yuz berdi. Qayta urinib ko‘ring.")


print("MeloTop ishga tushdi!")
bot.infinity_polling()
