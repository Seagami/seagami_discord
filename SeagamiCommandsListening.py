import discord
from discord.channel import VoiceChannel
from youtube_dl import YoutubeDL
from discord import FFmpegPCMAudio
from discord_components import ComponentsBot


number = 1
intents = discord.Intents.all()
seagami = ComponentsBot(command_prefix='.', intents = intents)


class commands_Listening:
    async def in_(ctx):
        if ctx.author.bot:
            return None
        try:
            global VoiceChannel
            VoiceChannel = await ctx.message.author.voice.channel.connect()
        except:
            try:
                await VoiceChannel.move_to(ctx.message.author.voice.channel)
            except:
                return None
    

    async def out_(ctx):
        if ctx.author.bot:
            return None
        try:
            await VoiceChannel.disconnect()
        except:
            return None


    async def play_(ctx, url):
        if ctx.author.bot:
            return None
        A = {'format': 'bestaudio','noplaylist':'True'}
        B = {'before_options': '-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5', 'options': '-vn'}
        if not VoiceChannel.is_playing():
            with YoutubeDL(A) as youtube_dl:
                L = youtube_dl.extract_info(url, download=False)
            URL = L['formats'][0]['url']
            VoiceChannel.play(discord.FFmpegPCMAudio(URL, **B))
            

    async def pause_(ctx: discord.Message):
        if VoiceChannel.is_playing():
            VoiceChannel.pause()


    async def resume_(ctx: discord.Message):
        try:
            VoiceChannel.resume()
        except:
            print('')


    async def stop_(ctx: discord.Message):
        global number
        if VoiceChannel.is_playing():
            VoiceChannel.stop()
            number = 0
        else:
            print('')


    async def replay_(ctx, url):
        global number
        if ctx.author.bot:
            return None
        try:
            global VoiceChannel
            VoiceChannel = await ctx.message.author.voice.channel.connect()  
        except:
            try:
                await VoiceChannel.move_to(ctx.message.author.voice.channel)
            except:
                pass
            number = 1
            Listening_function.again(ctx, url)


class Listening_function():
    def again(ctx, url):
        global number
        global music_now
        A = {'format': 'bestaudio', 'noplaylist':'True'}
        B = {'before_options': '-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5', 'options': '-vn'}
        if number:
            with YoutubeDL(A) as youtube_dl:
                L = youtube_dl.extract_info(url, download=False)
                URL = L['formats'][0]['url']
                if not VoiceChannel.is_playing():
                    VoiceChannel.play(FFmpegPCMAudio(URL, **B), after = lambda e: Listening_function.again(ctx, url))
