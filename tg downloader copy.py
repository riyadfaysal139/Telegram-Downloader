from telethon.sync import TelegramClient
from telethon.tl.types import DocumentAttributeAudio
import os

# === CONFIGURATION ===
api_id = 1234     # Replace with your API ID
api_hash = 'api hash'  # Replace with your API Hash
channel_username = 'https://t.me/jbrfgjfbfwjk'  # Bangla FLAC
download_folder = 'location/loc'  # Change path if needed
file_types = ['.mp3', '.wav', '.flac', '.zip','.m4a']  # Extend as needed

# Create folder if not exists
os.makedirs(download_folder, exist_ok=True)

# === TELEGRAM CONNECTION ===
client = TelegramClient('anon2', api_id, api_hash)
async def download_files():
    await client.start()
    async for message in client.iter_messages(channel_username):
        if message.file and message.file.name:
            filename = message.file.name
            file_ext = os.path.splitext(filename)[1].lower()
            dest_path = os.path.join(download_folder, filename)

            if file_ext in file_types:
                if os.path.exists(dest_path):
                    print(f"⏩ Skipping (already exists): {filename}")
                    continue
                print(f"⬇️ Downloading: {filename}")
                await message.download_media(file=dest_path)
    print("✅ Download completed.")

with client:
    client.loop.run_until_complete(download_files())