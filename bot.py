import logging
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

logging.basicConfig(format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO)

# /start စတင်သည့်မေးခွန်း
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

# Button Callback Handler
async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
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

    # --- ၄ ကြိမ်မြောက်နှင့် အထက် No နှိပ်လို့မရအောင် ပတ်ပြေးခြင်း ---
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
            text="ဒါမျိုးလုပ်ပါဂျင်းရာ အာဘွားဟီး လက်ထပ်ကြစို့", 
            reply_markup=reply_markup
        )

    # --- နေရာတစ်ခုခုကို ရွေးလိုက်လျှင် ---
    elif query.data == "selected":
        fancy_text = "𝙔𝙖... 𝙉𝙤𝙬 𝙮𝙤𝙪 𝙖𝙧𝙚 𝙢𝙮 𝙬𝙞𝙛𝙚"
        await query.edit_message_text(text=fancy_text)

def main():
    TOKEN = "8851521874:AAER_4S8qD0RnU2bGd6xgzOeGNpA2OJDies"
    
    application = Application.builder().token(TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(button_click))

    application.run_polling()

if __name__ == "__main__":
    main()
