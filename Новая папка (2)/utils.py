from datetime import datetime

def format_movie(movie):
    info = f"🎬 <b>{movie[1]}</b>\n\n"
    info += f"🕐 Davomiylik: {movie[3]}\n"
    info += f"💾 Hajm: {movie[4]} MB\n"
    info += f"📂 Tasnif: {movie[5]}\n"
    if movie[5] == "pullik":
        info += f"💰 Narx: {movie[6]} so‘m\n"
        info += "🎥 Quyida qisqa treylerni tomosha qiling 👇"
    info += f"\n\n🗓 Qo‘shilgan sana: {movie[8]}"
    return info

def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def movie_buttons(movie):
    """
    Film uchun mos tugmalarni hosil qiladi.
    Agar film bepul bo‘lsa — "Ko‘rish" tugmasi chiqadi.
    Agar pullik bo‘lsa — "Treylerni ko‘rish" va "Sotib olish" tugmalari chiqadi.
    """
    from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

    markup = InlineKeyboardMarkup(row_width=2)

    if movie[5] == "bepul":
        markup.add(
            InlineKeyboardButton("▶️ Ko‘rish", url=movie[2])
        )
    else:
        markup.add(
            InlineKeyboardButton("🎬 Treyler", url=movie[7]),  # treyler linki
            InlineKeyboardButton("💳 Sotib olish", callback_data=f"buy_{movie[0]}")
        )
    return markup
