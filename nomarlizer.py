import re
import unicodedata

def normalize_question(text: str) -> str:
    text = unicodedata.normalize('NFC', text)
    text = text.lower()
    text = re.sub(r'[?!]+', '', text)
    abbreviations = {
        "sp": "sản phẩm",
        "đh": "đơn hàng",
        "dh": "đơn hàng",
        "km": "khuyến mãi",
        "bh": "bảo hành",
        "vc": "vận chuyển",
        "ck": "chuyển khoản",
        "sdt": "số điện thoại",
        "sđt": "số điện thoại",
        "tk": "tài khoản",
        "ad": "quản trị viên"
    }
    words = text.split()
    text = ' '.join(abbreviations.get(word, word) for word in words)
    text = ''.join(text.split())
    return text
