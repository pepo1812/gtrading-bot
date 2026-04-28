"""
====================================================
  بوت تيليجرام - GTradingVIP_bot
  مع إشعارات الأدمن الفورية
====================================================
المتطلبات:
    pip install python-telegram-bot==20.7

التشغيل:
    python telegram_bot.py
"""

import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    filters,
    ContextTypes,
)

BOT_TOKEN      = "8522537924:AAHCAfG-lUnQ3OyuxCa11dP3qWJ9VygUGsE"
ADMIN_USERNAME = "@GT_P_SUPPORT_1"
ADMIN_CHAT_ID  = 5280143369
CHANNEL_NAME   = "G-Trading VIP"

PLANS = {
    "monthly":   {"label": "📅 شهري",   "price": "150$", "details": "وصول كامل لمدة شهر كامل"},
    "quarterly": {"label": "📆 3 شهور", "price": "375$", "details": "وصول كامل لمدة 3 شهور — أفضل قيمة"},
    "yearly":    {"label": "🗓 سنوي",   "price": "900$", "details": "وصول كامل لمدة سنة — أوفر سعر"},
}

PAYMENT_INFO = """
💳 *طرق الدفع المتاحة:*

• 🟡 Binance: `أضف بياناتك هنا`
• 📱 فودافون كاش: `أضف رقمك هنا`
• 💵 ويسترن يونيون: `أضف اسمك هنا`

✅ بعد الدفع ابعت *صورة الإيصال* للأدمن مباشرة 👇
"""

WELCOME_MSG = f"""
👋 *أهلاً بيك في بوت {CHANNEL_NAME}!*

أنا هساعدك تشترك في القناة الخاصة بيسر وسهولة.

اختار من القايمة دلوقتي 👇
"""

HOW_TO_MSG = """
📲 *خطوات الاشتراك في القناة:*

1️⃣ اختار الخطة المناسبة ليك من *أسعار الاشتراك*
2️⃣ اعمل الدفع عن طريق أي طريقة من *طرق الدفع*
3️⃣ ابعت *صورة الإيصال* للأدمن مباشرة
4️⃣ الأدمن هيراجع الإيصال ويبعتلك رابط القناة فوراً ✅

⏱ وقت التفعيل: خلال دقايق من استلام الإيصال
"""

logging.basicConfig(format="%(asctime)s | %(levelname)s | %(message)s", level=logging.INFO)
logger = logging.getLogger(__name__)

async def notify_admin(context, message):
    try:
        await context.bot.send_message(chat_id=ADMIN_CHAT_ID, text=message, parse_mode="Markdown")
    except Exception as e:
        logger.error(f"فشل إرسال إشعار للأدمن: {e}")

def main_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("💰 أسعار الاشتراك", callback_data="prices")],
        [InlineKeyboardButton("📲 كيفية الاشتراك", callback_data="how_to")],
        [InlineKeyboardButton("💳 طرق الدفع",      callback_data="payment")],
        [InlineKeyboardButton("👨‍💼 تواصل مع الأدمن",callback_data="admin")],
    ])

def plans_keyboard():
    kb = [[InlineKeyboardButton(f"{i['label']}  —  {i['price']}", callback_data=f"plan_{k}")] for k,i in PLANS.items()]
    kb.append([InlineKeyboardButton("🔙 رجوع", callback_data="back_main")])
    return InlineKeyboardMarkup(kb)

def back_keyboard():
    return InlineKeyboardMarkup([[InlineKeyboardButton("🔙 رجوع للقايمة", callback_data="back_main")]])

def contact_admin_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("💬 راسل الأدمن", url=f"https://t.me/{ADMIN_USERNAME.lstrip('@')}")],
        [InlineKeyboardButton("🔙 رجوع", callback_data="back_main")],
    ])

async def start(update, context):
    user = update.effective_user
    await notify_admin(context, f"🔔 *عضو جديد دخل البوت!*\n\n👤 {user.full_name}\n🔗 @{user.username or 'مفيش'}\n🆔 `{user.id}`")
    await update.message.reply_text(WELCOME_MSG, parse_mode="Markdown", reply_markup=main_keyboard())

async def button_handler(update, context):
    query = update.callback_query
    await query.answer()
    data = query.data
    user = update.effective_user

    if data == "back_main":
        await query.edit_message_text(WELCOME_MSG, parse_mode="Markdown", reply_markup=main_keyboard())
    elif data == "prices":
        await query.edit_message_text("📊 *خطط الاشتراك المتاحة:*\n\nاختار الخطة اللي تناسبك 👇", parse_mode="Markdown", reply_markup=plans_keyboard())
    elif data.startswith("plan_"):
        plan = PLANS.get(data.replace("plan_", ""))
        if plan:
            await notify_admin(context, f"💰 *عضو مهتم!*\n\n👤 {user.full_name}\n🔗 @{user.username or 'مفيش'}\n📋 {plan['label']} — {plan['price']}")
            await query.edit_message_text(f"{plan['label']}\n\n💰 *السعر:* {plan['price']}\n📝 {plan['details']}\n\nللاشتراك، ادفع وابعت الإيصال للأدمن 👇", parse_mode="Markdown", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("💳 طرق الدفع", callback_data="payment")],[InlineKeyboardButton("👨‍💼 تواصل مع الأدمن", callback_data="admin")],[InlineKeyboardButton("🔙 رجوع", callback_data="prices")]]))
    elif data == "how_to":
        await query.edit_message_text(HOW_TO_MSG, parse_mode="Markdown", reply_markup=back_keyboard())
    elif data == "payment":
        await query.edit_message_text(PAYMENT_INFO, parse_mode="Markdown", reply_markup=contact_admin_keyboard())
    elif data == "admin":
        await notify_admin(context, f"📩 *عضو عايز يتواصل!*\n\n👤 {user.full_name}\n🔗 @{user.username or 'مفيش'}\n🆔 `{user.id}`")
        await query.edit_message_text(f"👨‍💼 *تواصل مع الأدمن:*\n\n{ADMIN_USERNAME}\n\nابعت صورة الإيصال وهيتم التفعيل فوراً ✅", parse_mode="Markdown", reply_markup=contact_admin_keyboard())

async def handle_message(update, context):
    user = update.effective_user
    await notify_admin(context, f"✉️ *رسالة جديدة:*\n\n👤 {user.full_name}\n🔗 @{user.username or 'مفيش'}\n💬 {update.message.text}")
    await update.message.reply_text("👋 رسالتك وصلت! الأدمن هيرد عليك قريباً.\n\nأو استخدم الأزرار 👇", reply_markup=main_keyboard())

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    logger.info("البوت شغال...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
ه
