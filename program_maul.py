import discord
from discord.ext import commands
import random

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='b.', intents=intents)

@bot.command()
async def halo(ctx):
    await ctx.send('Halo!, Ada yang bisa saya bantu tentang cara mengurangi sampah rumah Tangga?')

# text bagimana cara mengurangi sampah
@bot.group(invoke_without_command=True)
async def bagaimana(ctx):
    pass

@bagaimana.group(invoke_without_command=True)
async def cara(ctx):
    pass

@cara.group(invoke_without_command=True)
async def mengurangi(ctx):
    pass

@mengurangi.command()
async def sampah(ctx):
    await ctx.send('Cara paling efektif untuk mengurangi sampah adalah dengan menerapkan prinsip 3R (Reduce, Reuse, Recycle), mengganti barang sekali pakai dengan yang dapat dipakai ulang, serta memilah dan mengolah sampah langsung dari sumbernya')

bot.run("TOKEN BOT")