from telegram import Update
from telegram.ext import ContextTypes
from database.db import save_item
from utils.helpers import detect_content_type


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle any incoming message and save it to the vault."""
    user_id = update.effective_user.id
    message = update.message

    content_type, content = detect_content_type(message)

    if content_type == "unknown" or not content:
        await message.reply_text("⚠️ I couldn't process that. Try sending text, a link, a document, or an image.")
        return

    # Check if user added a tag via caption or message prefix e.g. "#work this is a note"
    tag = "general"
    if message.caption and message.caption.startswith("#"):
        parts = message.caption.split(" ", 1)
        tag = parts[0][1:]  # strip the #
    elif content_type == "text" and content.startswith("#"):
        parts = content.split(" ", 1)
        tag = parts[0][1:]
        content = parts[1] if len(parts) > 1 else content

    await save_item(user_id, content_type, content, tag)

    icon = {"text": "📝", "link": "🔗", "document": "📄", "image": "🖼️"}.get(content_type, "📦")
    await message.reply_text(
        f"{icon} Saved to your vault!\n🏷 Tag: *{tag}*\n\n_Tip: Start your message with #tagname to organize items._",
        parse_mode="Markdown"
    )
