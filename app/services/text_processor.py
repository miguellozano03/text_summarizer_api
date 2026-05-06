import unicodedata
import re
from urllib.parse import unquote

def sanitize_for_prompt(text: str) -> str:
    text = unquote(text)
    text = unicodedata.normalize("NFC", text)
    text = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', text)  # markdown links
    text = re.sub(r'https?://\S+', '', text)
    text = re.sub(r'\n{3,}', '\n\n', text)
    text = re.sub(r'[ \t]+', ' ', text)
    text = re.sub(r'^\s+$', '', text, flags=re.MULTILINE)
    return text.strip()