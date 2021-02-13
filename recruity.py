# recruity.py
import os
import discord
intents = discord.Intents.default()
intents.typing = False
intents.presences = False

from discord.utils import get
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')
client = discord.Client()

@client.event
async def on_ready():
    print(f'{client.user} has connected to Discord!')

#Create channel on !apply message or remind people how to read
@client.event
async def on_message(message):

    guild = message.guild
    app_category = 'Recruits - In Progress'
    category = discord.utils.get(guild.categories, name=app_category)
    app_channel = 'application - ' + message.author.display_name
    admin_role = get(guild.roles, name="Officer")
    overwrites = {
        guild.default_role: discord.PermissionOverwrite(read_messages=False),
        admin_role: discord.PermissionOverwrite(read_messages=True, send_messages=True),
        guild.me: discord.PermissionOverwrite(read_messages=True, send_messages=True),
        message.author: discord.PermissionOverwrite(read_messages=True, send_messages=True)
    }

    if message.author == client.user:
        return

    if message.content == '!apply' and message.channel.name == 'application-info':
        await guild.create_text_channel(app_channel,category=category,overwrites=overwrites)
        await message.delete()

    if message.content != '!apply' and message.channel.name == 'application-info':
        await message.author.send('READING REMINDER GOES HERE')
        await message.delete()
    

#Send Application after channel is created
@client.event
async def on_guild_channel_create(channel):

    guild = channel.guild
    app_category = 'Recruits - In Progress'
    category = discord.utils.get(guild.categories, name=app_category)

    if channel.category == category:
        await channel.send('APPLICATION GOES HERE')

client.run(TOKEN)