import discord
from discord.ext import commands
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)
@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık')

@bot.command()
async def recycle(ctx, arg):
    if arg == "plastic":
        await ctx.send("Plastik, geri dönüşüm kutusuna atılmalıdır! Çevre için tehlikelidir")
    elif arg == "food":
        await ctx.send("Yemekler, geri dönüştürülemez. Çöpe atılmalıdır.")
    elif arg == "glass":
        await ctx.send("Cam geri dönüştürülebilir!")
    elif arg == "metal":
        await ctx.send("Metal geri dönüştürülebilir!")
    elif arg == "paper":
        await ctx.send("Kağıt geri dönüştürülebilir!")
    elif arg == "":
        await ctx.send("Lütfen geri dönüştürmek istediğiniz maddeyi belirtin: plastic, food, glass, metal, paper")
    else:
        await ctx.send("Üzgünüm, bu madde hakkında bilgi yok.")


bot.run("")
