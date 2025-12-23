import os

# قراءة توكن البوت من متغير البيئة
BOT_TOKEN = os.environ.get("BOT_TOKEN")

if not BOT_TOKEN:
    raise RuntimeError("❌ BOT_TOKEN غير موجود في Secrets أو المتغيرات البيئية")
