import discord
from discord.ext import commands

# กำหนดคีย์ในการเชื่อมต่อกับบอท Discord ของคุณ
TOKEN = input("กรุณากรอก โทเค้นบอทของคุณ : ")

channelid = int(input("กรุณากรอก ชาแนลข้องคุณที่ต้องการสแปม : "))
message = input("กรุณากรอก ข้อความที่ต้องการสแปม : ")
amount = int(input("กรุณากรอก จำนวนที่ต้องการสแปม : "))


bot = commands.Bot(command_prefix='!', intents=discord.Intents.all())



@bot.event
async def on_ready():
    print(f'{bot.user.name} has connected to Discord!')
    channel = bot.get_channel(channelid)
    for i in range(amount):
        await channel.send(content=message)

bot.run(TOKEN)
