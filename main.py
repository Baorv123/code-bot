import telebot
import json

TOKEN = "8290318240:AAFt7DDmy-W7HSamDbZgADU8iL2gx_PxskU"
bot = telebot.TeleBot(TOKEN)

def to_dang2(data: dict) -> dict:
    """Chuyển Dạng 1 -> Dạng 2 (escape object con)."""
    for key in ["_gcl_ls", "UGPHONE-MQTT"]:
        if key in data and isinstance(data[key], (dict, list)):
            data[key] = json.dumps(data[key], ensure_ascii=False)
    return data

def to_dang1(data: dict) -> dict:
    """Chuyển Dạng 2 -> Dạng 1 (parse chuỗi thành object)."""
    for key in ["_gcl_ls", "UGPHONE-MQTT"]:
        if key in data and isinstance(data[key], str):
            try:
                data[key] = json.loads(data[key])
            except:
                pass
    return data

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(
        message,
        "👋 Gửi LocalStorage UgPhone:\n- Nếu là **Dạng 1** → tôi chuyển thành **Dạng 2**.\n- Nếu là **Dạng 2** → tôi chuyển thành **Dạng 1**.",
        parse_mode="Markdown"
    )

@bot.message_handler(func=lambda m: True, content_types=['text'])
def auto_convert(message):
    try:
        data = json.loads(message.text)
        # Xác định dạng
        if any(k in data and isinstance(data[k], str) and data[k].startswith("{") for k in ["_gcl_ls", "UGPHONE-MQTT"]):
            # Là Dạng 2 => chuyển sang Dạng 1
            converted = json.dumps(to_dang1(data), ensure_ascii=False, indent=2)
            note = "Đã chuyển từ **Dạng 2 → Dạng 1**"
        else:
            # Là Dạng 1 => chuyển sang Dạng 2
            converted = json.dumps(to_dang2(data), ensure_ascii=False, indent=2)
            note = "Đã chuyển từ **Dạng 1 → Dạng 2**"
        bot.reply_to(message, f"✅ {note}:\n```json\n{converted}\n```", parse_mode="Markdown")
    except Exception as e:
        bot.reply_to(message, f"⛔ Không thể xử lý JSON: {e}")

print("Bot is running...")
bot.infinity_polling()