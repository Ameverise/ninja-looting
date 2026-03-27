from telethon import TelegramClient, events
from config import API_ID, API_HASH, TELEGRAM_CHANNELS
from detector import find_promo_candidates
from redeemer import redeem_code

client = TelegramClient("session", API_ID, API_HASH)

@client.on(events.NewMessage(chats=TELEGRAM_CHANNELS))
async def handler(event):
    text = event.raw_text
    promos = find_promo_candidates(text)

    for promo in promos:
        redeem_code(promo)

def start():
    client.start()
    client.run_until_disconnected()
