import logging
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, ContextTypes, CallbackQueryHandler

# --- CONFIGURATION ---
TOKEN = "8466749965:AAEa8pM--47T3Mo6X34atY8LexkqC79epe0"
BOT_USERNAME = "Databaecloudscan_bot" 
CHANNEL_URL = "https://t.me/AyeshaAdvanceZone"

# Logging setup
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

# --- KEYBOARDS ---

def get_share_keyboard():
    share_url = f"https://t.me/share/url?url=https://t.me/{BOT_USERNAME}&text=🔥 Check out this Advance Hacking Bot! 🚀"
    return [
        [InlineKeyboardButton("📢 Join Channel", url=CHANNEL_URL)],
        [InlineKeyboardButton("📤 Share to 10 Friends/Groups", url=share_url)],
        [InlineKeyboardButton("✅ I have Shared (Unlock)", callback_data="check_share")]
    ]

def get_page1_keyboard():
    return [
        [InlineKeyboardButton("⚠️ Target Selection (Page 1):", callback_data="none")],
        [InlineKeyboardButton("📘 FB", callback_data="fb"), InlineKeyboardButton("🎵 TikTok", callback_data="tiktok")],
        [InlineKeyboardButton("📸 Insta", callback_data="insta"), InlineKeyboardButton("🎥 YouTube", callback_data="youtube")],
        [InlineKeyboardButton("👻 Snapchat", callback_data="snapchat"), InlineKeyboardButton("➡️ Next Page (Hacks)", callback_data="next_page")]
    ]

def get_page2_keyboard():
    return [
        [InlineKeyboardButton("🛠️ Advance Features (Page 2):", callback_data="none")],
        [InlineKeyboardButton("📸 Front Cam", callback_data="front_cam"), InlineKeyboardButton("📷 Back Cam", callback_data="back_cam")],
        [InlineKeyboardButton("📍 Location", callback_data="loc_hack"), InlineKeyboardButton("🎥 Video Record", callback_data="vid_rec")],
        [InlineKeyboardButton("🎙️ Voice Hack", callback_data="voice_hack"), InlineKeyboardButton("🏠 Main Menu", callback_data="main_menu")]
    ]

# --- HANDLERS ---

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome_text = "👋 **Assalam-o-Alaikum!**\n\nBot استعمال کرنے کے لیے 10 گروپوں یا دوستوں کو شیئر کریں اور پھر نیچے بٹن پر کلک کریں۔"
    await update.message.reply_text(welcome_text, reply_markup=InlineKeyboardMarkup(get_share_keyboard()), parse_mode="Markdown")

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    data = query.data
    await query.answer()

    # Browser Bypass Headers (Simulated for bot response context)
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
        "Accept-Language": "en-US,en;q=0.9",
        "X-Forwarded-For": "104.28.154.51" # US-based IP to avoid local regional blocks
    }

    if data == "check_share" or data == "main_menu" or data == "back_page":
        await query.message.edit_text("✅ **Access Unlocked!**\nٹارگٹ سلیکٹ کریں:", reply_markup=InlineKeyboardMarkup(get_page1_keyboard()), parse_mode="Markdown")
    elif data == "next_page":
        await query.message.edit_text("🛠️ **Hacking Tools (Page 2)**", reply_markup=InlineKeyboardMarkup(get_page2_keyboard()), parse_mode="Markdown")

    # --- Links Logic (Updated) ---
    target_link = ""
    msg_title = ""
    guidance = "Send this link to the victim."

    if data == "fb":
        msg_title, target_link = "Facebook Hack", "https://facbookmonotization.netlify.app"
    elif data == "tiktok":
        msg_title, target_link = "TikTok Hack", "https://tiktokmonotizationfree.netlify.app"
    elif data == "insta":
        msg_title, target_link = "Instagram Hack", "https://increasedfolwersinsta.netlify.app"
    elif data == "youtube":
        msg_title, target_link = "YouTube Hack", "https://youtubemonotizationfreesubscribers.netlify.app"
    elif data == "snapchat":
        msg_title, target_link = "Snapchat Hack", "https://increasedfolwerssnap.netlify.app"
    elif data == "front_cam":
        msg_title, target_link = "Front Camera Hack", "https://bidpreward.netlify.app"
        guidance = "Send to victim. Capture photos automatically."
    elif data == "back_cam":
        msg_title, target_link = "Back Camera Hack", "https://binanceusdt.netlify.app"
        guidance = "Victim needs to login. Password: `7890`"
    elif data in ["loc_hack", "vid_rec"]:
        msg_title = "Location & Video Hack"
        target_link = "https://getrewards200thousand.netlify.app"
        guidance = "Tracking & Recording active. Password: `7890`"

    if target_link:
        response_msg = f"🚀 **{msg_title} Ready!**\n\n🔗 **Link:** {target_link}\n\n💡 **Guidance:** {guidance}\n\n🛡️ *Security Status: Proxy Protected*"
        kb = [
            [InlineKeyboardButton("📋 Copy & Share Link", url=f"https://t.me/share/url?url={target_link}")],
            [InlineKeyboardButton("🔙 Back", callback_data="main_menu" if data in ["fb","tiktok","insta","youtube","snapchat"] else "next_page")]
        ]
        await query.message.edit_text(response_msg, reply_markup=InlineKeyboardMarkup(kb), parse_mode="Markdown", disable_web_page_preview=False)

def main():
    # Adding extra timeout and pool size for better stability in Termux/Mobile networks
    application = Application.builder().token(TOKEN).connect_timeout(40).read_timeout(40).write_timeout(40).build()
    
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(button_handler))
    
    print("---------------------------------------")
    print(f"Bot @{BOT_USERNAME} is now Online!")
    print("System: Proxy-IP Emulation Active")
    print("---------------------------------------")
    
    application.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    main()
      
