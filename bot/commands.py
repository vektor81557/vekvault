from telegram import Update
from telegram.ext import ContextTypes
from database.db import get_recent_items, search_items, delete_item
from utils.helpers import format_item


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Welcome to *VekVault* — your personal second brain.\n\n"
        "Just forward or send me anything:\n"
        "• Text notes\n"
        "• Links\n"
        "• Documents\n"
        "• Images\n\n"
        "I'll store and organize everything for you.\n\n"
        "*Commands:*\n"
        "/recent — See your last 5 saved items\n"
        "/search <keyword> — Search your vault\n"
        "/delete <id> — Delete an item by ID\n"
        "/help — Show this message",
        parse_mode="Markdown"
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await start(update, context)


async def recent(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    items = await get_recent_items(user_id)

    if not items:
        await update.message.reply_text("Your vault is empty. Start sending me stuff!")
        return

    response = "🗂 *Recent items:*\n\n" + "\n\n".join(format_item(i) for i in items)
    await update.message.reply_text(response, parse_mode="Markdown")


async def search(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    if not context.args:
        await update.message.reply_text("Usage: /search <keyword>")
        return

    keyword = " ".join(context.args)
    items = await search_items(user_id, keyword)

    if not items:
        await update.message.reply_text(f"No results for *{keyword}*.", parse_mode="Markdown")
        return

    response = f"🔍 *Results for \"{keyword}\":*\n\n" + "\n\n".join(format_item(i) for i in items)
    await update.message.reply_text(response, parse_mode="Markdown")


async def delete(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    if not context.args or not context.args[0].isdigit():
        await update.message.reply_text("Usage: /delete <id>")
        return

    item_id = int(context.args[0])
    await delete_item(user_id, item_id)
    await update.message.reply_text(f"🗑 Item #{item_id} deleted.")
