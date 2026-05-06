import os
import asyncio

from pyrogram import Client
from pyrogram.types import InlineQueryResultCachedVoice

# ==================================================
# CONFIG
# ==================================================

BOT_TOKEN = "8692651606:AAG_oxRacnlhBUWawqYY2bb9YAVbpN_5pqE"

API_ID = 32358159
API_HASH = "ca29940c10db120d33ebbf509e1ab1e7"

# ПАПКА СО ЗВУКАМИ
SOUNDS_FOLDER = r"C:\sounds"

# ТВОЙ TELEGRAM ID
OWNER_ID = 1691954640

BOT_USERNAME = "soundsdbot"

# ==================================================

app = Client(
    "soundsdbot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)

sounds = []

# ==================================================
# LOAD SOUNDS
# ==================================================

async def load_sounds():

    global sounds

    sounds.clear()

    if not os.path.exists(SOUNDS_FOLDER):

        print("ПАПКА НЕ НАЙДЕНА")
        return

    files = os.listdir(SOUNDS_FOLDER)

    print(f"Найдено файлов: {len(files)}")

    for file in files:

        # ТОЛЬКО OGG
        if not file.lower().endswith(".ogg"):
            continue

        path = os.path.join(SOUNDS_FOLDER, file)

        try:

            print(f"КЕШ: {file}")

            # ==================================================
            # БОТ КИДАЕТ ВОЙС ТОЛЬКО ТЕБЕ
            # ==================================================

            msg = await app.send_voice(
                chat_id=OWNER_ID,
                voice=path,
                disable_notification=True
            )

            sounds.append({

                "name":
                os.path.splitext(file)[0].lower(),

                "file_id":
                msg.voice.file_id

            })

            print(f"OK: {file}")

        except Exception as e:

            print(f"ERROR {file}: {e}")

# ==================================================
# INLINE SEARCH
# ==================================================

@app.on_inline_query()
async def inline_handler(client, inline_query):

    query = inline_query.query.lower().strip()

    results = []

    for i, sound in enumerate(sounds):

        # ПОИСК
        if query and query not in sound["name"]:
            continue

        results.append(

            InlineQueryResultCachedVoice(

                id=str(i),

                voice_file_id=sound["file_id"],

                title=f"🎵 {sound['name']}"

            )
        )

    try:

        # ==================================================
        # INLINE МОГУТ ЮЗАТЬ ВСЕ
        # ==================================================

        await inline_query.answer(
            results=results[:50],

            cache_time=1,

            is_personal=False
        )

        print(
            f"INLINE: "
            f"{inline_query.from_user.id} | "
            f"{query} | "
            f"{len(results)}"
        )

    except Exception as e:

        print("INLINE ERROR:", e)

# ==================================================
# START
# ==================================================

async def main():

    await app.start()

    print("=" * 50)
    print("PUBLIC INLINE SOUNDSDBOT")
    print("=" * 50)

    print("Бот могут юзать все")
    print("ГС кешируются только тебе")

    print(
        f"\nИспользование:\n"
        f"@{BOT_USERNAME} meme\n"
    )

    await load_sounds()

    print("=" * 50)
    print(f"Загружено звуков: {len(sounds)}")
    print("=" * 50)

    await asyncio.Event().wait()

# ==================================================

app.run(main())
