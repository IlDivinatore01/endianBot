# IndianStatsStickerBot

Bot Telegram che invia automaticamente (o su comando) uno sticker sempre aggiornato in un canale. Lo sticker viene recuperato dinamicamente dal set configurato, così funziona anche se cambia ogni 15 minuti.

---

## Funzionalità

- Invia automaticamente uno sticker dal set alle 16:00 ogni giorno (scheduler)
- Risponde al comando `/indian` nel canale inviando lo sticker più recente
- Non espone mai dati sensibili: token e ID canale vengono gestiti tramite file `.env`
- Facilmente deployabile su VPS/server con systemd

---

## Requisiti

- Python 3.8+
- Una VPS/server o ambiente sempre acceso (consigliato, non obbligatorio per test locali)
- Un canale Telegram e un bot (creato tramite BotFather)

---

## Installazione

1. **Clona il repository**
```
git clone https://github.com/IlDivinatore01/endianBot.git
cd bot
```

2. **Crea e attiva un virtual environment**
```
python3 -m venv venv
source venv/bin/activate
```

3. **Installa le dipendenze**
```
pip install -r requirements.txt
```

4. **Crea il file di ambiente**
- Copia il file di esempio fornito:
  ```
  cp .env.example .env
  ```
- Compila `.env` con:
  ```
  BOT_TOKEN=il_tuo_token_telegram
  CHANNEL_ID=-100xxxxxxxxx
  STICKER_SET_NAME=indiastats_by_indiastickerbot
  STICKER_EMOJI=😊
  ```

---

## Avvio manuale (test locale)
```
source venv/bin/activate
python endian.py
```
---

## Deploy come servizio di sistema (systemd)

Esempio file `/etc/systemd/system/telegram-bot.service`:
```
[Unit]
Description=Telegram Bot Service
After=network.target

[Service]
User=il_tuo_utente_unix
WorkingDirectory=/percorso/tuo/progetto
ExecStart=/percorso/tuo/progetto/venv/bin/python /percorso/tuo/progetto/endian.py
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```
Poi:
```
sudo systemctl daemon-reload
sudo systemctl enable telegram-bot.service
sudo systemctl start telegram-bot.service
```
---

## Sicurezza

- **Il file `.env` NON deve mai essere caricato su GitHub**. Solo lo `.env.example` va in repo!
- Salva i tuoi segreti/local config solo in `.env`.
- Aggiungi sempre `.env` nel file `.gitignore`.

---

## Struttura tipica della repo
```
/bot
├─ endian.py
├─ requirements.txt
├─ .env.example
├─ .gitignore
└─ venv/ (NON su git)
```
---

## Contribuire e segnalazioni

- Pull request e suggerimenti sono benvenuti!
- Per errori o idee, apri una issue su GitHub.

---

**Made with ❤️ by Osvaldo**

