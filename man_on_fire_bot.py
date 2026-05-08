import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# ==========================================
#        Man on Fire 2026 Bot
# ==========================================

BOT_TOKEN      = "8623075453:AAHqaXdDdZW4NGnOAdT3099JDFkFLlIM-88"
CHANNEL_ID     = -1003984532708
CHANNEL_LINK   = "https://t.me/+FVYqIDP3-z83MTY0"
VIDEO_PATH     = "2_5413610679502412993.mp4"

# ==========================================

bot = telebot.TeleBot(BOT_TOKEN)

def is_member(user_id: int) -> bool:
    try:
        status = bot.get_chat_member(CHANNEL_ID, user_id).status
        return status in ["member", "administrator", "creator"]
    except Exception:
        return False

def ask_to_join(chat_id: int):
    markup = InlineKeyboardMarkup(row_width=1)
    markup.add(
        InlineKeyboardButton("🔥 اشترك في القناة", url=CHANNEL_LINK),
        InlineKeyboardButton("✅ اشتركت، تحقق الآن", callback_data="check_sub"),
    )
    bot.send_message(
        chat_id,
        "🎬 Man on Fire 2026\n\n"
        "🔒 للحصول على الفيلم يجب أولاً الاشتراك في قناتنا!\n\n"
        "1️⃣ اضغط (اشترك في القناة)\n"
        "2️⃣ ثم اضغط (اشتركت، تحقق الآن)",
        reply_markup=markup,
    )

def send_video(chat_id: int):
    bot.send_chat_action(chat_id, "upload_video")
    bot.send_message(chat_id, "⏳ جاري إرسال الفيلم، انتظر قليلاً...")
    try:
        with open(VIDEO_PATH, "rb") as video:
            bot.send_video(
                chat_id,
                video,
                caption=(
                    "🔥 Man on Fire 2026\n\n"
                    "استمتع بمشاهدة الفيلم 🎬\n\n"
                    "🤖 @ManOnFire2026Bot"
                ),
                supports_streaming=True,
            )
    except FileNotFoundError:
        bot.send_message(
            chat_id,
            "⚠️ لم يتم العثور على ملف الفيديو!\n"
            "تأكد أن الملف موجود في نفس مجلد الكود باسم:\n"
            "2_5413610679502412993.mp4"
        )

@bot.message_handler(commands=["start"])
def cmd_start(message):
    user_id = message.from_user.id
    if is_member(user_id):
        send_video(user_id)
    else:
        ask_to_join(user_id)

@bot.callback_query_handler(func=lambda call: call.data == "check_sub")
def cb_check_sub(call):
    user_id = call.from_user.id
    if is_member(user_id):
        bot.answer_callback_query(call.id, "✅ تم التحقق! جاري إرسال الفيلم 🔥")
        try:
            bot.delete_message(call.message.chat.id, call.message.message_id)
        except Exception:
            pass
        send_video(user_id)
    else:
        bot.answer_callback_query(
            call.id,
            "❌ لم يتم التحقق من اشتراكك!\nاشترك في القناة أولاً ثم اضغط زر التحقق.",
            show_alert=True,
        )

if __name__ == "__main__":
    print("🔥 Man on Fire 2026 Bot — يعمل الآن...")
    bot.infinity_polling(timeout=60, long_polling_timeout=60)
