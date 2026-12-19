import discord
import asyncio
import os
import time
import msvcrt
from dotenv import load_dotenv
load_dotenv()

token = os.getenv('TOKEN')

async def spam_ativo(client, chats, msg):
    while True:
        for chat_id in chats:
            channel = client.get_channel(chat_id)

            if channel:
                for content in msg:
                    print(f'Sending message to {channel}: {content}')
                    await channel.send(content)
                    await asyncio.sleep(1)
            else:
                print(f'Channel {chat_id} not found')

async def spam_determinado(client, chats, msg, tempo):
    inicio = time.monotonic()

    while time.monotonic() - inicio < tempo:
        for chat_id in chats:
            channel = client.get_channel(chat_id)

            if channel:
                for content in msg:
                    print(f'Sending message to {channel}: {content}')
                    await channel.send(content)
                    await asyncio.sleep(1)
            else:
                print(f'Channel {chat_id} not found')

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
        try:
            opcao = input("\n Deseja manter o spam ativo ou apenas por um tempo determinado? (1 para spam ativo, 2 para spam determinado): ")
            if opcao not in ["1", "2"]:
                print("\nOpção inválida")
                os.system("cls" if os.name == "nt" else "clear")
                msvcrt.getch()
                os.system("cls" if os.name == "nt" else "clear")
                exit()
            if opcao == "1":
                print("\nATENÇÃO: O spam ativo irá continuar até que você pare o programa.")
                print("PRESSIONE QUALQUER TECLA PARA INICIAR O SPAM...")
                msvcrt.getch()
                await spam_ativo(self, chats, msg)
            elif opcao == "2":
                tempo = int(input("Digite o tempo em segundos para o spam: "))
                print(f"\n ATENÇÃO: O spam determinado irá continuar por {tempo} segundos. \nO spam irá enviar em todos os canais especificados acima e só depois disso irá parar.")
                print("PRESSIONE QUALQUER TECLA PARA INICIAR O SPAM...")
                msvcrt.getch()
                await spam_determinado(self, chats, msg, tempo)
                os.system("cls" if os.name == "nt" else "clear")
                print("\nSpam determinado concluído")
                print("PRESSIONE QUALQUER TECLA PARA SAIR...")
                msvcrt.getch()
                exit()
        except KeyboardInterrupt:
            print("\nSpam interrompido pelo usuário")
            print("PRESSIONE QUALQUER TECLA PARA SAIR...")
            msvcrt.getch()
            os.system("cls" if os.name == "nt" else "clear")
            exit()

client = MyClient()
client.run(token)