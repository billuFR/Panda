import discord
from discord.ext import commands
import asyncio

TOKEN = MTQ2ODU3NTU0NDk2NTU5OTM2NA.G0q2Os.cjCTilFeYfeDXwm3V600Of9lFEwGl9nPjx177IMTQ2ODU3NTU0NDk2NTU5OTM2NA.G0q2Os.cjCTilFeYfeDXwm3V600Of9lFEwGl9nPjx177I

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)

# READY EVENT
@bot.event
async def on_ready():
    print(f"Security Bot Online: {bot.user}")

# AUTO DELETE LINKS
@bot.event
async def on_message(message):
    if message.author.bot:
        return

    if "http://" in message.content or "https://" in message.content:
        await message.delete()
        await message.channel.send(f"{message.author.mention} Links are not allowed!", delete_after=5)

    await bot.process_commands(message)

# ANTI SPAM
spam_tracker = {}

@bot.event
async def on_message_edit(before, after):
    await bot.process_commands(after)

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    user = message.author.id
    spam_tracker.setdefault(user, []).append(message.created_at)

    spam_tracker[user] = [t for t in spam_tracker[user] if (message.created_at - t).seconds < 5]

    if len(spam_tracker[user]) > 5:
        await message.channel.send(f"{message.author.mention} Stop spamming!")
        await message.author.timeout(discord.utils.utcnow() + discord.timedelta(seconds=30))

    await bot.process_commands(message)

# KICK COMMAND
@bot.command()
@commands.has_permissions(kick_members=True)
async def kick(ctx, member: discord.Member, *, reason="No reason"):
    await member.kick(reason=reason)
    await ctx.send(f"{member} kicked | {reason}")

# BAN COMMAND
@bot.command()
@commands.has_permissions(ban_members=True)
async def ban(ctx, member: discord.Member, *, reason="No reason"):
    await member.ban(reason=reason)
    await ctx.send(f"{member} banned | {reason}")

# LOCK CHANNEL
@bot.command()
@commands.has_permissions(manage_channels=True)
async def lock(ctx):
    await ctx.channel.set_permissions(ctx.guild.default_role, send_messages=False)
    await ctx.send("🔒 Channel locked.")

# UNLOCK CHANNEL
@bot.command()
@commands.has_permissions(manage_channels=True)
async def unlock(ctx):
    await ctx.channel.set_permissions(ctx.guild.default_role, send_messages=True)
    await ctx.send("🔓 Channel unlocked.")

bot.run(TOKEN)
