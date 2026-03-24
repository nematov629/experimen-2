import telebot
from telebot import types
import os

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

user_state = {}

# START
@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("Correct", "Speaking Part 2", "Writing")

    bot.send_message(
        message.chat.id,
        "Assalomu aleykum 👋\nHello 🇬🇧",
        reply_markup=markup
    )

# MAIN HANDLER
@bot.message_handler(func=lambda message: True)
def handle(message):
    text = message.text
    chat_id = message.chat.id

    # MENU
    if text == "Correct":
        user_state[chat_id] = "correct"
        bot.send_message(chat_id, "✍️ Write a sentence in English:")

    elif text == "Speaking Part 2":
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add("IELTS", "CEFR", "Back")
        bot.send_message(chat_id, "🎤 Choose type:", reply_markup=markup)

    elif text == "Writing":
        user_state[chat_id] = "writing"
        bot.send_message(chat_id, "📝 Send your writing. I will improve it.")

    # SPEAKING
    elif text == "IELTS":
        bot.send_message(chat_id,
            "🎤 IELTS Speaking Part 2:\n\n"
            "Describe a person who inspires you.\n"
            "- Who is this person?\n"
            "- How do you know them?\n"
            "- Why do they inspire you?\n"
            "Explain your answer.")

    elif text == "CEFR":
        bot.send_message(chat_id,
            "🎤 CEFR Speaking:\n\n"
            "Talk about your favorite place.\n"
            "Where is it? Why do you like it?")

    elif text == "Back":
        start(message)

    # USER INPUT PROCESS
    else:
        state = user_state.get(chat_id)

        if state == "correct":
            correct_text(message)

        elif state == "writing":
            improve_text(message)

# CORRECT FUNCTION (IMPROVED LOGIC)
def correct_text(message):
    text = message.text.lower()

    if "goed" in text:
        reply = "❌ 'goed' noto‘g‘ri.\n✅ 'went' ishlatiladi (past tense of 'go')."
    elif "i am go" in text:
        reply = "❌ 'I am go' noto‘g‘ri.\n✅ 'I am going' yoki 'I go' bo‘ladi."
    elif "he go" in text:
        reply = "❌ 'He go' noto‘g‘ri.\n✅ 'He goes' (3rd person singular)."
    elif "yesterday" in text and "go" in text:
        reply = "❌ 'go' noto‘g‘ri zamon.\n✅ 'went' ishlating (past tense)."
    else:
        reply = "✅ Looks good!\n👉 Try to use correct grammar and tenses."

    bot.send_message(message.chat.id, reply)

# WRITING FUNCTION (IMPROVED)
def improve_text(message):
    text = message.text

    improved = text.capitalize()

    bot.send_message(message.chat.id,
        f"📝 Improved version:\n{improved}\n\n"
        "👉 Add more details and use better grammar for higher score.")

print("Bot ishlayapti...")
bot.polling()