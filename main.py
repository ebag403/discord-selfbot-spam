import discord
import asyncio
import time
import os
from dotenv import load_dotenv
load_dotenv()

token = os.getenv('TOKEN')

class MyClient(discord.Client):
    async def on_ready(self):
        msg = [
            "mensagem1",
            "mensagem2",
            "mensagem3",
            "mensagem4",
            "mensagem5"
        ]
        print(f'We have logged in as {self.user}')

        chats = [
            "CHANNEL_ID_1",
            "CHANNEL_ID_2",
            "CHANNEL_ID_3",
            "CHANNEL_ID_4",
            "CHANNEL_ID_5"
        ]

        while True:
            for chat_id in chats:
                channel = self.get_channel(chat_id)

                if channel:
                    for content in msg:
                        print(f'Sending message to {channel}: {content}')
                        await channel.send(content)
                        await asyncio.sleep(1)
                else:
                    print(f'Channel {chat_id} not found')

client = MyClient()
client.run(token)