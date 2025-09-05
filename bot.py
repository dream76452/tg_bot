#Enable class Update for get from tg (command, message)
from telegram import Update
#Enable tools for creat tg bot (app, command handler, context)
from telegram.ext import Application, CommandHandler, ContextTypes
import os
TOKEN="7968766493:AAFvR1-hKaKZPfBaLfThb1LCZqPFWdzjvzU"
#command /start
async def start(update:Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hello")
    os.system("./script.sh")
    
    

def main():
    app = Application.builder().token(TOKEN).build()
    #if write /start run func start
    app.add_handler(CommandHandler("start",start))

    print("Bot running...")
    
    #bot wait your message
    app.run_polling()
#if __name__ == "__main__":
main()