from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import os

TOKEN = os.environ.get("BOT_TOKEN")

users = {}  # user_id: referral_count
MIN_REF = 5

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id not in users:
        users[user_id] = 0
    await update.message.reply_text(
        f"👋 Welcome!\n\n🔗 Refer {MIN_REF} users to withdraw.\n"
        f"Your referrals: {users[user_id]}\n\n/use_ref\n/withdraw"
    )

async def use_ref(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    users[user_id] += 1
    await update.message.reply_text(
        f"✅ Referral added!\nTotal referrals: {users[user_id]}"
    )

async def withdraw(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if users.get(user_id, 0) < MIN_REF:
        await update.message.reply_text(
            f"❌ Withdraw Failed!\nYou need {MIN_REF} referrals."
        )
    else:
        await update.message.reply_text(
            "✅ Withdraw Successful!\n💸 Payment will be processed soon."
        )

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("use_ref", use_ref))
app.add_handler(CommandHandler("withdraw", withdraw))

app.run_polling()