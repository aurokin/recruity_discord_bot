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
    officer_category = 'Officer Discussion'
    ocategory = discord.utils.get(guild.categories, name=officer_category)
    officer_channel = 'discussion - ' + message.author.display_name
    admin_role = get(guild.roles, name="Officer")
    advisor_role = get(guild.roles, name="Advisor")

    overwrites = {
        guild.default_role: discord.PermissionOverwrite(read_messages=False),
        admin_role: discord.PermissionOverwrite(read_messages=True, send_messages=True),
        advisor_role: discord.PermissionOverwrite(read_messages=True, send_messages=True),
        guild.me: discord.PermissionOverwrite(read_messages=True, send_messages=True),
        message.author: discord.PermissionOverwrite(read_messages=True, send_messages=True)
    }
    overwrites2 = {
        guild.default_role: discord.PermissionOverwrite(read_messages=False),
        admin_role: discord.PermissionOverwrite(read_messages=True, send_messages=True),
        advisor_role: discord.PermissionOverwrite(read_messages=True, send_messages=True),
        guild.me: discord.PermissionOverwrite(read_messages=True, send_messages=True)
    }

    if message.content == '!apply' and message.channel.name == 'application-info':
        await guild.create_text_channel(app_channel,category=category,overwrites=overwrites)
        await guild.create_text_channel(officer_channel,category=ocategory,overwrites=overwrites2)
        await message.delete()
        role = discord.utils.get(guild.roles, name="Applicant")
        user = message.author
        await user.add_roles(role)

    if message.content != '!apply' and message.channel.name == 'application-info':
        await message.author.send('Please use the !apply command to start the application process. All messages are removed from this channel. Thank you!')
        await message.delete()
    

#Send Application after channel is created
@client.event
async def on_guild_channel_create(channel):

    guild = channel.guild
    app_category = 'Recruits - In Progress'
    officer_category = 'Officer Discussion'
    category = discord.utils.get(guild.categories, name=app_category)
    ocategory = discord.utils.get(guild.categories, name=officer_category)

    embed = discord.Embed(
        title= "Overclock Guild Application",
            url= "http://overclock.gg",
            description= "Please complete this application as a response in this channel. Officers and Advisors will review it and get back to you in time. Thank you.",
            color = discord.Color.blue())
    embed.set_author(name="Overclock Officers", icon_url="https://i.imgur.com/c8wBt4I.png")
    embed.add_field(name="Online name:", value="\u200b", inline=False)
    embed.add_field(name="Will you be able to make the listed guild time (Yes/No)?", value="""Tue:  8.30PM - 12.00AM EST
                                                                                              Wed:  8.30PM - 12.00AM EST
                                                                                              Thur: 8.30PM - 12.00AM EST
                                                                                              Mon:  8.30PM - 12.00AM EST""", inline=False)
    embed.add_field(name="How many hours a day would you say you play World of Warcraft?", value="\u200b", inline=False)
    embed.add_field(name="What time of day are you most active on the game", value="(Morning/Afternoon/Evening/Late Night)?", inline=False)
    #embed.add_field(name="\u200b", value="\u200b")
    embed.add_field(name="What Role/Class are you applying as? We consider all exceptional players regardless of current recruitment need", value="\u200b", inline=False)
    embed.add_field(name="Link your Warcraft Logs profile:", value="\u200b", inline=False)
    embed.add_field(name="Link a log of a raid where you feel like you performed exceptionally:", value="\u200b", inline=False)
    embed.add_field(name="Link your raiding talent tree (https://tbc.wowhead.com/talent-calc):", value="\u200b", inline=False)
    embed.add_field(name="Link a screenshot, clip, or stream of your current UI:", value="\u200b", inline=False)
    embed.add_field(name="We require that you have 2 alts for splits.", value="Are you able to fulfil this requirement, and what class,spec, and race do you plan to play? Feel free to list other alts here as well.", inline=False)
    #embed.add_field(name="\u200b", value="\u200b")
    embed.add_field(name="What previous experience do you have, either in classic WoW, or retail WoW", value="(Rankings/Speed Running/Guilds/Servers/etc)?", inline=False)
    embed.add_field(name="What did you enjoy most about other guilds that you have raided with?", value="\u200b", inline=False)
    embed.add_field(name="What did you enjoy the least about other guilds that you have raided with?", value="\u200b", inline=False)
    embed.add_field(name="Why are you interested in joining Overclock?", value="What makes you an above average candidate for our roster?", inline=False)
                 
    if channel.category == category:
        await channel.send(embed=embed)

client.run(TOKEN)
