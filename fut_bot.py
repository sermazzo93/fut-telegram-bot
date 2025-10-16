import asyncio
import telegram
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from datetime import datetime

# --- CONFIGURAZIONE ---
# Inserisci qui le informazioni che hai salvato prima
BOT_TOKEN = '7899098730:AAH9mhALsiSKrPqoVPBDL5s2XcBcqn7uEzg'
CHAT_ID = '-1003173108864' 

# --- MESSAGGI ---
# Personalizza i messaggi che il bot invierà
MESSAGGIO_ORARIO = "⏰ È ora di relistare le carte su FUT! Forza!"
MESSAGGIO_SPECIALE_1807 = "✨ Messaggio speciale delle 18:07! Non dimenticate le sfide e gli obiettivi giornalieri! 🔥"

ORA_INIZIO_ATTIVITA = 8   # Il bot inizia a mandare messaggi dalle 8:00
ORA_FINE_ATTIVITA = 24  # Il bot smette di mandare messaggi dopo le 23:00

# --- MESSAGGI ---
MESSAGGIO_NORMALE = "⏰ Ricorda di relistare le carte su FUT!"
MESSAGGIO_SPECIALE_1807 = "✨ Messaggio speciale delle 18:07! Non dimenticate le sfide e gli obiettivi giornalieri! 🔥"

# Inizializza il bot
bot = telegram.Bot(token=BOT_TOKEN)

# --- FUNZIONE DI TEST (ASINCRONA) ---
async def invia_messaggio_test():
    testo_test = "✅ Bot avviato con successo (versione asincrona)! Il messaggio di test è arrivato."
    try:
        # Aggiunto 'await' per attendere l'invio del messaggio
        await bot.send_message(chat_id=CHAT_ID, text=testo_test)
        print("--- MESSAGGIO DI TEST INVIATO CON SUCCESSO ---")
        return True
    except Exception as e:
        print(f"--- ERRORE NEL MESSAGGIO DI TEST: {e} ---")
        print("Controlla di nuovo il token e il chat ID.")
        return False

# --- FUNZIONE DI INVIO MESSAGGI (ASINCRONA) ---
async def invia_messaggio_programmato():
    now = datetime.now()
    ora_corrente = now.hour
    if ORA_INIZIO_ATTIVITA <= ora_corrente < ORA_FINE_ATTIVITA:
        messaggio_da_inviare = MESSAGGIO_SPECIALE_1807 if ora_corrente == 18 else MESSAGGIO_NORMALE
        try:
            # Aggiunto 'await' per attendere l'invio del messaggio
            await bot.send_message(chat_id=CHAT_ID, text=messaggio_da_inviare)
            print(f"[{now.strftime('%H:%M:%S')}] Messaggio programmato inviato.")
        except Exception as e:
            print(f"Errore durante l'invio del messaggio programmato: {e}")
    else:
        print(f"[{now.strftime('%H:%M:%S')}] Il bot è in pausa notturna. Nessun messaggio inviato.")

# --- FUNZIONE PRINCIPALE DI AVVIO (ASINCRONA) ---
async def main():
    # Esegui subito la funzione di test
    if not await invia_messaggio_test():
        print("Lo script verrà terminato a causa di un errore nella configurazione.")
        return # Ferma lo script se il test fallisce

    # Inizializza lo scheduler asincrono
    scheduler = AsyncIOScheduler(timezone="Europe/Rome")
    scheduler.add_job(invia_messaggio_programmato, 'cron', minute=7)
    scheduler.start()
    
    print(f"Bot in esecuzione. Sarà attivo dalle {ORA_INIZIO_ATTIVITA}:07 alle {ORA_FINE_ATTIVITA-1}:07.")
    
    # Mantiene lo script attivo
    try:
        while True:
            await asyncio.sleep(3600)
    except (KeyboardInterrupt, SystemExit):
        print("Bot in fase di spegnimento...")
        scheduler.shutdown()

# Avvio del programma
if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Script arrestato dall'utente.")