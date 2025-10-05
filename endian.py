import os
from dotenv import load_dotenv

from telegram import Update
from telegram.ext import Application, MessageHandler, filters
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
import asyncio
from datetime import datetime

# Carica variabili dal file .env nella directory corrente
load_dotenv()

# Configurazione tramite variabili d’ambiente
BOT_TOKEN         = os.getenv("BOT_TOKEN")
CHANNEL_ID        = os.getenv("CHANNEL_ID")
STICKER_SET_NAME  = os.getenv("STICKER_SET_NAME", "indiastats_by_indiastickerbot")  # fallback
STICKER_EMOJI     = os.getenv("STICKER_EMOJI", "😊")

async def get_current_sticker_id(application):
    """Recupera il file_id più recente dello sticker dal set"""
    try:
        sticker_set = await application.bot.get_sticker_set(STICKER_SET_NAME)
        # Cerca per emoji, oppure usa il primo sticker
        for sticker in sticker_set.stickers:
            if sticker.emoji == STICKER_EMOJI:
                return sticker.file_id
        return sticker_set.stickers[0].file_id
    except Exception as e:
        print(f"Errore nel recupero del file_id: {e}")
        return None

async def invia_sticker_giornaliero(application):
    """Funzione che invia lo sticker al canale"""
    sticker_id = await get_current_sticker_id(application)
    if sticker_id:
        await application.bot.send_sticker(
            chat_id=CHANNEL_ID,
            sticker=sticker_id
        )
        print(f"Sticker inviato alle {datetime.now()}")
    else:
        print("Errore: impossibile recuperare il file_id dello sticker")

async def gestisci_comando_canale(update: Update, context):
    """Gestisce i comandi inviati nel canale"""
    if update.channel_post and str(update.channel_post.chat_id) == str(CHANNEL_ID):
        text = update.channel_post.text
        if text and text.startswith('/indian'):
            sticker_id = await get_current_sticker_id(context.application)
            if sticker_id:
                await context.bot.send_sticker(
                    chat_id=CHANNEL_ID,
                    sticker=sticker_id
                )
                print(f"Sticker inviato tramite comando /indian alle {datetime.now()}")
            else:
                print("Errore: impossibile recuperare il file_id dello sticker")

async def main():
    application = Application.builder().token(BOT_TOKEN).build()
    application.add_handler(
        MessageHandler(
            filters.TEXT & filters.ChatType.CHANNEL,
            gestisci_comando_canale
        )
    )
    await application.initialize()
    await application.start()
    await application.updater.start_polling(
        allowed_updates=[Update.CHANNEL_POST, Update.MESSAGE]
    )
    scheduler = AsyncIOScheduler()
    scheduler.add_job(
        invia_sticker_giornaliero,
        trigger=CronTrigger(hour=16, minute=0),
        args=[application],
        id='sticker_giornaliero'
    )
    scheduler.start()
    print("Bot avviato!")
    print("- Sticker automatico alle 16:00 ogni giorno")
    print("- Comando /indian disponibile nel canale")
    print(f"- Recupero dinamico dal set: {STICKER_SET_NAME}")
    try:
        await asyncio.Event().wait()
    except (KeyboardInterrupt, SystemExit):
        await application.updater.stop()
        await application.stop()
        await application.shutdown()
        scheduler.shutdown()
        raise

if __name__ == '__main__':
    asyncio.run(main())
