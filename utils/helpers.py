import re


def detect_content_type(message) -> tuple[str, str]:
    """Detect what kind of content was sent and return (type, content)."""
    if message.document:
        return "document", message.document.file_name or "unnamed_file"
    if message.photo:
        return "image", message.photo[-1].file_id
    if message.text:
        if re.search(r'https?://\S+', message.text):
            return "link", message.text
        return "text", message.text
    return "unknown", ""


def format_item(item: tuple) -> str:
    """Format a DB row into a readable string."""
    item_id, content_type, content, tag, created_at = item
    icon = {
        "text": "📝",
        "link": "🔗",
        "document": "📄",
        "image": "🖼️",
    }.get(content_type, "📦")

    date = created_at[:10]  # YYYY-MM-DD
    preview = content[:80] + "..." if len(content) > 80 else content

    return f"{icon} [{item_id}] *{tag}* — {date}\n`{preview}`"
