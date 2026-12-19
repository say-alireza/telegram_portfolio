import os
from dotenv import load_dotenv
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    ApplicationBuilder,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
)

# Load environment variables from .env
load_dotenv()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RESUME_PDF_PATH = os.path.join(BASE_DIR, "AlirezaRahimpanah-main.pdf")
WEBSITE_URL = "https://alirezarp.is-a.dev/"
GITHUB_URL = "https://github.com/say-alireza"
LINKEDIN_URL = "https://linkedin.com/in/alireza-rahimpanah-b7010a301"
TELEGRAM_URL = "https://t.me/say_alirexa"

# ------------------------------------------------------------------------------
# World & Game Configuration (Bilingual: FA & EN)
# ------------------------------------------------------------------------------

MAP_SIZE = 5
START_POS = (2, 4)  # (x, y)

UI_TEXT = {
    "fa": {
        "title": "<b>Alireza Dev Bot</b>",
        "xp": "XP",
        "progress": "پیشرفت",
        "current_loc": "مکان فعلی",
        "discovered": "کشف‌شده",
        "empty_tile": "مسیر خالی",
        "empty_inspect": "اینجا فقط یک فضای خالی است. به سمت یکی از نمادهای نقشه حرکت کنید.",
        "start_hint": "با جهت‌نماها روی نقشه حرکت کنید تا هر بخش به‌صورت خودکار باز شود.",
        "reset_msg": "بازی از نو شروع شد.",
        "lang_switched": "زبان به فارسی تغییر کرد.",
        "completed": "<b>عنوان دریافت شد:</b> <code>Alireza Explorer</code>",
        "btn_reset": "ریست",
        "btn_lang": "EN",
        "btn_resume": "دانلود رزومه (PDF)",
        "btn_website": "ورود به وب‌سایت",
        "resume_caption": "رزومه اصلی علیرضا رحیم‌پناه (PDF)",
        "resume_missing": "فایل رزومه PDF در پوشه ربات پیدا نشد.",
    },
    "en": {
        "title": "<b>Alireza Dev Bot</b>",
        "xp": "XP",
        "progress": "Progress",
        "current_loc": "Location",
        "discovered": "Discovered",
        "empty_tile": "Empty Path",
        "empty_inspect": "Nothing here yet. Move towards one of the landmarks on the map.",
        "start_hint": "Use the arrow buttons to move around. Landmarks open automatically when you step on them.",
        "reset_msg": "Game restarted.",
        "lang_switched": "Language switched to English.",
        "completed": "<b>Title Unlocked:</b> <code>Alireza Explorer</code>",
        "btn_reset": "Reset",
        "btn_lang": "FA",
        "btn_resume": "Download Resume (PDF)",
        "btn_website": "Visit Website",
        "resume_caption": "Alireza Rahimpanah — Full Resume (PDF)",
        "resume_missing": "Resume PDF file was not found in the bot directory.",
    },
}

LOCATIONS = {
    (2, 4): {
        "icon": "🏠",
        "xp": 10,
        "fa": {
            "title": "نقطه شروع (درباره من)",
            "description": (
                "سلام، من علیرضا رحیم‌پناه هستم — توسعه‌دهنده فول‌استک (دورکاری / ریموت).\n"
                "تمرکز اصلی من روی توسعه وب از صفر تا صد است: بک‌اندهای پایدار با Python و Django "
                "در کنار رابط‌های کاربری مدرن با React و Next.js و ربات‌های کاربردی تلگرام.\n"
                "تحصیلات: کارشناسی مهندسی کامپیوتر — دانشگاه بیرجند (۱۴۰۲ تا اکنون)"
            ),
        },
        "en": {
            "title": "Spawn Point (About Me)",
            "description": (
                "Hi, I'm Alireza Rahimpanah — a Full-Stack Developer available for remote work.\n"
                "Focused on end-to-end web development: building robust backends with Python & Django "
                "alongside modern, responsive interfaces with React & Next.js and practical Telegram bots.\n"
                "Education: BSc in Computer Engineering — University of Birjand (2023 - Present)"
            ),
        },
    },
    (0, 2): {
        "icon": "🏰",
        "xp": 25,
        "fa": {
            "title": "Experience Castle",
            "description": (
                "سوابق کاری و تجربه‌ها:\n"
                "- <b>توسعه‌دهنده فریلنسر وب</b> (دورکاری • اکنون)\n"
                "  طراحی و اجرای پلتفرم‌های وب اختصاصی، داشبوردهای مدیریتی، ابزارهای اتوماسیون و ادغام‌های بلادرنگ با Next.js، React و Django.\n"
                "- <b>کارآموز توسعه فرانت‌اند</b> — جهاد دانشگاهی بیرجند (آذر ۱۴۰۲ تا مرداد ۱۴۰۳)\n"
                "  توسعه رابط‌های کاربری با JavaScript و Bootstrap زیر نظر مهندس مهاجر (مسئول IT)."
            ),
        },
        "en": {
            "title": "Experience Castle",
            "description": (
                "Work Experience:\n"
                "- <b>Freelance Full-Stack Developer</b> (Remote • Present)\n"
                "  Building custom web platforms, business dashboards, internal management tools, and API integrations using Django, React, and Next.js.\n"
                "- <b>Frontend Developer Intern</b> — Jahad-e Daneshgahi, Birjand (Dec 2023 - Aug 2024)\n"
                "  Built frontend user interfaces using JavaScript and Bootstrap under the supervision of Eng. Mohajer (Head of IT)."
            ),
        },
    },
    (2, 0): {
        "icon": "🌲",
        "xp": 35,
        "fa": {
            "title": "Project Forest",
            "description": (
                "نمونه‌کارها و پروژه‌های برگزیده:\n"
                "- <a href='https://epdcommunity.ir/'>باشگاه انگلیسی EPD</a>: پلتفرم وب با رزرواسیون صندلی و اتصال تلگرام\n"
                "- <a href='http://files.arvingaran.com/'>فروشگاه فایل آروین‌گران</a>: مارکت‌پلیس دانلود فایل‌ها و جزوات تخصصی\n"
                "- <a href='https://github.com/say-alireza/local-chat-app'>پیام‌رسان شبکه محلی (LAN Chat)</a>: چت بلادرنگ متن‌باز با Next.js، Django و WebSockets\n"
                "- <a href='https://say-alireza.github.io/Wee/'>وب‌سایت رستوران Wee</a>: طراحی اختصاصی معرفی و منوی آنلاین\n"
                "- <a href='https://t.me/persiangifs_bot'>ربات تلگرام گیف فارسی</a>: جستجوی اینلاین گیف با عبارات فارسی\n"
                "- <a href='https://github.com/say-alireza/trade-bot-pannel-front-end'>پنل مدیریت ربات ترید</a>: داشبورد با Django و Bootstrap\n"
                "- <a href='https://github.com/say-alireza/gamehub-react'>پلتفرم Game Hub</a>: آرشیو و فروشگاه بازی با React"
            ),
        },
        "en": {
            "title": "Project Forest",
            "description": (
                "Featured Projects:\n"
                "- <a href='https://epdcommunity.ir/'>EPD Community</a>: English discussion club platform with booking & Telegram integration\n"
                "- <a href='http://files.arvingaran.com/'>Arvingaran Files</a>: Digital file store for browsing and downloading resources\n"
                "- <a href='https://github.com/say-alireza/local-chat-app'>LAN Chat Application</a>: Open-source real-time local chat (Next.js, Django, WebSockets)\n"
                "- <a href='https://say-alireza.github.io/Wee/'>Wee Restaurant</a>: Custom restaurant website built for a client\n"
                "- <a href='https://t.me/persiangifs_bot'>Persian GIF Bot</a>: Inline Persian GIF search Telegram bot\n"
                "- <a href='https://github.com/say-alireza/trade-bot-pannel-front-end'>Trading Bot Panel</a>: Management panel built with Django, Bootstrap & REST API\n"
                "- <a href='https://github.com/say-alireza/gamehub-react'>Game Hub</a>: Game store platform built with React"
            ),
        },
    },
    (4, 2): {
        "icon": "⛰️",
        "xp": 30,
        "fa": {
            "title": "Skill Mountain",
            "description": (
                "تخصص‌ها و مهارت‌ها:\n"
                "- Backend &amp; DB: Python (80%), Django (80%), PostgreSQL (70%), WebSockets (70%)\n"
                "- Frontend: React (80%), JavaScript (80%), Next.js (70%), TypeScript (70%)\n"
                "- Tools &amp; DevOps: Git (80%), REST APIs (80%), Docker (60%)"
            ),
        },
        "en": {
            "title": "Skill Mountain",
            "description": (
                "Skill Tree:\n"
                "- Backend &amp; DB: Python (80%), Django (80%), PostgreSQL (70%), WebSockets (70%)\n"
                "- Frontend: React (80%), JavaScript (80%), Next.js (70%), TypeScript (70%)\n"
                "- Tools &amp; DevOps: Git (80%), REST APIs (80%), Docker (60%)"
            ),
        },
    },
    (0, 4): {
        "icon": "🌐",
        "xp": 20,
        "fa": {
            "title": "Website &amp; Resume",
            "description": (
                "برای دیدن نسخه کامل وب‌سایت پورتفولیو و دانلود مستقیم رزومه PDF از دکمه‌های زیر استفاده کنید:\n"
                f"- وب‌سایت: <a href='{WEBSITE_URL}'>alirezarp.is-a.dev</a>\n"
                f"- گیت‌هاب: <a href='{GITHUB_URL}'>github.com/say-alireza</a>"
            ),
        },
        "en": {
            "title": "Website &amp; Resume",
            "description": (
                "Visit the full portfolio website or download the PDF resume directly using the buttons below:\n"
                f"- Website: <a href='{WEBSITE_URL}'>alirezarp.is-a.dev</a>\n"
                f"- GitHub: <a href='{GITHUB_URL}'>github.com/say-alireza</a>"
            ),
        },
    },
    (4, 4): {
        "icon": "🐉",
        "xp": 50,
        "fa": {
            "title": "Final Boss Arena",
            "description": (
                "به باس فاینال رسیدید! برای همکاری روی پروژه‌های فریلنسری و توسعه وب در دسترسم (سریع‌ترین پاسخ در تلگرام):\n"
                f"- Telegram: <a href='{TELEGRAM_URL}'>@say_alirexa</a>\n"
                "- Email: a.rahimpanah71@gmail.com\n"
                f"- LinkedIn: <a href='{LINKEDIN_URL}'>Alireza Rahimpanah</a>\n"
                f"- Website: <a href='{WEBSITE_URL}'>alirezarp.is-a.dev</a>"
            ),
        },
        "en": {
            "title": "Final Boss Arena",
            "description": (
                "You reached the final boss! Available for freelance projects and web development (fastest response on Telegram):\n"
                f"- Telegram: <a href='{TELEGRAM_URL}'>@say_alirexa</a>\n"
                "- Email: a.rahimpanah71@gmail.com\n"
                f"- LinkedIn: <a href='{LINKEDIN_URL}'>Alireza Rahimpanah</a>\n"
                f"- Website: <a href='{WEBSITE_URL}'>alirezarp.is-a.dev</a>"
            ),
        },
    },
}

PLAYERS = {}


# ------------------------------------------------------------------------------
# Game Engine Logic
# ------------------------------------------------------------------------------

def init_player(user_id: int, lang: str = "fa") -> dict:
    PLAYERS[user_id] = {
        "x": START_POS[0],
        "y": START_POS[1],
        "xp": 0,
        "visited": set(),
        "lang": lang,
    }
    return PLAYERS[user_id]


def get_player(user_id: int) -> dict:
    if user_id not in PLAYERS:
        return init_player(user_id, lang="fa")
    return PLAYERS[user_id]


def render_map(px: int, py: int) -> str:
    rows = []
    for y in range(MAP_SIZE):
        row = []
        for x in range(MAP_SIZE):
            if (x, y) == (px, py):
                row.append("🧙")
            elif (x, y) in LOCATIONS:
                row.append(LOCATIONS[(x, y)]["icon"])
            else:
                row.append("⬜")
        rows.append(" ".join(row))
    return "\n".join(rows)


def inspect_current_tile(player: dict) -> str:
    lang = player["lang"]
    ui = UI_TEXT[lang]
    pos = (player["x"], player["y"])

    if pos in LOCATIONS:
        loc = LOCATIONS[pos]
        loc_text = loc[lang]
        if pos not in player["visited"]:
            player["visited"].add(pos)
            player["xp"] += loc["xp"]
            return f"<b>{loc['icon']} {loc_text['title']}</b> (+{loc['xp']} XP)\n{loc_text['description']}"
        return f"<b>{loc['icon']} {loc_text['title']}</b>\n{loc_text['description']}"
    return ui["empty_inspect"]


def build_screen_text(player: dict, event_message: str = "") -> str:
    lang = player["lang"]
    ui = UI_TEXT[lang]

    total_locations = len(LOCATIONS)
    visited_count = len(player["visited"])
    progress = int((visited_count / total_locations) * 100)
    current_pos = (player["x"], player["y"])

    text = (
        f"{ui['title']}\n\n"
        f"{render_map(player['x'], player['y'])}\n\n"
        f"<b>{ui['xp']}:</b> {player['xp']} | <b>{ui['progress']}:</b> {progress}% ({visited_count}/{total_locations})\n"
    )

    if current_pos in LOCATIONS:
        loc = LOCATIONS[current_pos]
        text += f"<b>{ui['current_loc']}:</b> {loc['icon']} {loc[lang]['title']} — <i>{ui['discovered']}</i>\n"
    else:
        text += f"<b>{ui['current_loc']}:</b> {ui['empty_tile']}\n"

    if event_message:
        text += f"\n────────────\n{event_message}"

    if visited_count == total_locations:
        text += f"\n\n{ui['completed']}"

    return text


def build_language_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton("فارسی", callback_data="set_lang_fa"),
                InlineKeyboardButton("English", callback_data="set_lang_en"),
            ]
        ]
    )


def build_keyboard(lang: str) -> InlineKeyboardMarkup:
    ui = UI_TEXT[lang]
    return InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton("·", callback_data="noop"),
                InlineKeyboardButton("⬆️", callback_data="move_up"),
                InlineKeyboardButton("·", callback_data="noop"),
            ],
            [
                InlineKeyboardButton("⬅️", callback_data="move_left"),
                InlineKeyboardButton("🔍", callback_data="inspect"),
                InlineKeyboardButton("➡️", callback_data="move_right"),
            ],
            [
                InlineKeyboardButton(ui["btn_lang"], callback_data="toggle_lang"),
                InlineKeyboardButton("⬇️", callback_data="move_down"),
                InlineKeyboardButton(ui["btn_reset"], callback_data="reset"),
            ],
            [
                InlineKeyboardButton(ui["btn_resume"], callback_data="download_resume"),
                InlineKeyboardButton(ui["btn_website"], url=WEBSITE_URL),
            ],
        ]
    )


# ------------------------------------------------------------------------------
# Telegram Handlers
# ------------------------------------------------------------------------------

async def send_resume_pdf(chat_id: int, context: ContextTypes.DEFAULT_TYPE, lang: str) -> None:
    ui = UI_TEXT[lang]
    if os.path.exists(RESUME_PDF_PATH):
        with open(RESUME_PDF_PATH, "rb") as pdf_file:
            await context.bot.send_document(
                chat_id=chat_id,
                document=pdf_file,
                filename="Alireza-Rahimpanah-Resume.pdf",
                caption=ui["resume_caption"],
            )
    else:
        await context.bot.send_message(chat_id=chat_id, text=ui["resume_missing"])


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    welcome_text = (
        "<b>Welcome to Alireza Dev Bot</b>\n"
        "Explore my projects, skills, experience, and download my resume as a quick interactive map.\n\n"
        "<b>به Alireza Dev Bot خوش آمدید</b>\n"
        "برای مشاهده نمونه‌کارها، مهارت‌ها، سوابق و دریافت رزومه روی نقشه تعاملی، زبان خود را انتخاب کنید:"
    )
    await update.message.reply_text(
        welcome_text,
        reply_markup=build_language_keyboard(),
        parse_mode="HTML",
    )


async def resume_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.effective_user.id
    player = get_player(user_id)
    await send_resume_pdf(update.effective_chat.id, context, player["lang"])


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()

    data = query.data
    if data == "noop":
        return

    user_id = query.from_user.id

    # Initial language selection
    if data in ("set_lang_fa", "set_lang_en"):
        lang = "fa" if data == "set_lang_fa" else "en"
        player = init_player(user_id, lang=lang)
        event_message = inspect_current_tile(player)
        text = build_screen_text(player, event_message)
        await query.edit_message_text(
            text=text,
            reply_markup=build_keyboard(lang),
            parse_mode="HTML",
            disable_web_page_preview=True,
        )
        return

    player = get_player(user_id)
    lang = player["lang"]
    event_message = ""

    if data == "download_resume":
        await send_resume_pdf(query.message.chat_id, context, lang)
        return

    if data == "toggle_lang":
        new_lang = "en" if lang == "fa" else "fa"
        player["lang"] = new_lang
        lang = new_lang
        event_message = inspect_current_tile(player) if (player["x"], player["y"]) in LOCATIONS else UI_TEXT[lang]["lang_switched"]

    elif data == "reset":
        player = init_player(user_id, lang=lang)
        event_message = UI_TEXT[lang]["reset_msg"] + "\n\n" + inspect_current_tile(player)

    elif data in ("move_up", "move_down", "move_left", "move_right"):
        if data == "move_up" and player["y"] > 0:
            player["y"] -= 1
        elif data == "move_down" and player["y"] < MAP_SIZE - 1:
            player["y"] += 1
        elif data == "move_left" and player["x"] > 0:
            player["x"] -= 1
        elif data == "move_right" and player["x"] < MAP_SIZE - 1:
            player["x"] += 1

        # Auto-inspect as soon as the player steps onto a landmark
        pos = (player["x"], player["y"])
        if pos in LOCATIONS:
            event_message = inspect_current_tile(player)

    elif data == "inspect":
        event_message = inspect_current_tile(player)

    new_text = build_screen_text(player, event_message)

    try:
        await query.edit_message_text(
            text=new_text,
            reply_markup=build_keyboard(lang),
            parse_mode="HTML",
            disable_web_page_preview=True,
        )
    except Exception:
        pass


def main() -> None:
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise ValueError("BOT_TOKEN is not set in environment or .env file.")
    app = ApplicationBuilder().token(token).build()

    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(CommandHandler("resume", resume_command))
    app.add_handler(CallbackQueryHandler(button_handler))

    print("Alireza Dev Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
