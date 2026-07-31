import logging
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update, InlineQueryResultGame
from telegram.ext import Application, CommandHandler, @
        )

    elif query.data == "no_5":
        keyboard = [
            [InlineKeyboardButton("YES BABY", callback_data="yes_baby")],
            [InlineKeyboardButton("no", callback_data="no_4")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            text="ချစ်ပါဆို ဂျင်းမကတော့", 
            reply_markup=reply_markup
        )

    # --- yes baby ကို နှိပ်လိုက်ရင် ---
    elif query.data == "yes_baby":
        keyboard = [
            [InlineKeyboardButton("Seaside Garden Venue", callback_data="selected")],
            [InlineKeyboardButton("Fairy Light Canopy", callback_data="selected")],
            [InlineKeyboardButton("Grand Floral Hall", callback_data="selected")],
            [InlineKeyboardButton("Mountain View Arch", callback_data="selected")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            text="ဒါမှပေါ့ဂျင်းရဲ့ အာဘွားဟီး လက်ထပ်ကြစို့ မွ", 
            reply_markup=reply_markup
        )

    elif query.data == "selected":
        await query.edit_message_text(text="On my Mama love you so much and now you are my wife ")
GAME_SHORT_NAME = "jinjingame"

# ၁။ /start စတင်သည့်မေးခွန်း
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    keyboard = [
        [InlineKeyboardButton("yes baby", callback_data="yes_baby")],
        [InlineKeyboardButton("no", callback_data="no_1")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "ဂီ့ကိုချစ်လားဂျင်း", 
        reply_markup=reply_markup
    )

# ၂။ /game ခိုင်းရင် Game ပို့ပေးမည့် function
async def send_game(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_game(game_short_name=GAME_SHORT_NAME)

# ၃။ @atheingiisbot jinjingame လို့ ရိုက်ရင် ပေါ်လာစေမည့် Inline Query
async def inline_query_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.inline_query.query
    results = [
        InlineQueryResultGame(id="1", game_short_name=GAME_SHORT_NAME)
    ]
    await update.inline_query.answer(results)

# Button နှင့် Game Callback Handler
async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    
    # ဂိမ်းထဲက Play Jinjin ခလုတ်ကို နှိပ်လိုက်ရင် Web Game URL ဖွင့်ပေးမည်
    if query.game_short_name:
        game_url = "https://thigihtun323-hue.github.io/Jinjingame/"
        await query.answer(url=game_url)
        return

    await query.answer()

    # --- NO နှိပ်သည့် အကြိမ်လိုက် တုံ့ပြန်မှုများ ---
    if query.data == "no_1":
        keyboard = [
            [InlineKeyboardButton("yes baby", callback_data="yes_baby")],
            [InlineKeyboardButton("no", callback_data="no_2")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            text="အာဘွားပေးမှာနော်", 
            reply_markup=reply_markup
        )

    elif query.data == "no_2":
        keyboard = [
            [InlineKeyboardButton("yes baby", callback_data="yes_baby")],
            [InlineKeyboardButton("no", callback_data="no_3")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            text="ချစ်လိုက်ပါဂျင်းရာဂီချောတယ်လေ", 
            reply_markup=reply_markup
        )

    elif query.data == "no_3":
        keyboard = [
            [InlineKeyboardButton("YES BABY", callback_data="yes_baby")],
            [InlineKeyboardButton("no", callback_data="no_4")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            text="ချစ်ပါဆို ဂျင်းမကတော့", 
            reply_markup=reply_markup
        )

    elif query.data == "no_4":
        keyboard = [
            [InlineKeyboardButton("no", callback_data="no_5")],
            [InlineKeyboardButton("YES BABY", callback_data="yes_baby")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            text="ချစ်ပါဆို ဂျင်းမကတော့", 
            reply_markup=reply_markup
        )

    elif query.data == "no_5":
        keyboard = [
            [InlineKeyboardButton("YES BABY", callback_data="yes_baby")],
            [InlineKeyboardButton("no", callback_data="no_4")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            text="ချစ်ပါဆို ဂျင်းမကတော့", 
            reply_markup=reply_markup
        )

    # --- yes baby ကို နှိပ်လိုက်ရင် ---
    elif query.data == "yes_baby":
        keyboard = [
            [InlineKeyboardButton("Seaside Garden Venue", callback_data="selected")],
            [InlineKeyboardButton("Fairy Light Canopy", callback_data="selected")],
            [InlineKeyboardButton("Grand Floral Hall", callback_data="selected")],
            [InlineKeyboardButton("Mountain View Arch", callback_data="selected")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            text="ဒါမှပေါ့ဂျင်းရဲ့ အာဘွားဟီး လက်ထပ်ကြစို့ မွ", 
            reply_markup=reply_markup
        )

    elif query.data == "selected":
        await query.edit_message_text(text="On my Mama love you so much and now you are my wife ")
