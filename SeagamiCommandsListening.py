import discord
from discord.channel import VoiceChannel
from youtube_dl import YoutubeDL
from discord import FFmpegPCMAudio


number = 1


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
            TITLE = L[str('title')]
            embed = discord.Embed(color = 0xff9a9e) 
            embed.add_field(name = "> ```🌷신청하신 노래를 1회 재생 합니다.```", value = "``🌷일시정지 🌷다시듣기 🌷그만듣기를 사용하실 수 있습니다.``", inline = False)
            embed.set_footer(text = TITLE)
            await ctx.send(embed = embed)
            VoiceChannel.play(discord.FFmpegPCMAudio(URL, **B))


    async def pause_(ctx):
        if ctx.author.bot:
            return None
        if VoiceChannel.is_playing():
            VoiceChannel.pause()
            embed = discord.Embed(color = 0xff9a9e)
            embed.add_field(name = "```🌷일시 정지```", value = "``재생 중인 노래를 일시 정지 하였습니다.``", inline = False)
            await ctx.channel.send(embed = embed)
        else:
            embed = discord.Embed(color = 0xff9a9e)
            embed.add_field(name = "```🌷일시 정지```", value = "``지금은 노래가 재생되지 않고 있습니다.``", inline = False)
            await ctx.channel.send(embed = embed)


    async def resume_(ctx):
        if ctx.author.bot:
            return None
        try:
            VoiceChannel.resume()
        except:
            embed = discord.Embed(color = 0xff9a9e)
            embed.add_field(name = "```🌷다시 듣기```", value = "``지금은 노래가 재생되지 않고 있습니다.``", inline = False)
            await ctx.channel.send(embed = embed)
        else:
            embed = discord.Embed(color = 0xff9a9e)
            embed.add_field(name = "```🌷다시 듣기```", value = "``일시 정지한 노래를 다시 재생하였습니다.``", inline = False)
            await ctx.channel.send(embed = embed)


    async def stop_(ctx):
        global number
        if ctx.author.bot:
            return None
        if VoiceChannel.is_playing():
            VoiceChannel.stop()
            number = 0
            embed = discord.Embed(color = 0xff9a9e)
            embed.add_field(name = "```🌷그만 듣기```", value = "``재생 중인 노래를 종료했습니다.``", inline = False)
            await ctx.channel.send(embed = embed)
        else:
            embed = discord.Embed(color = 0xff9a9e)
            embed.add_field(name = "```🌷그만 듣기```", value = "``지금은 노래가 재생되지 않고 있습니다.``", inline = False)
            await ctx.channel.send(embed = embed)


    async def replay_(ctx, url):
        global number
        A = {'format': 'bestaudio', 'noplaylist':'True'}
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
            with YoutubeDL(A) as youtube_dl:
                L = youtube_dl.extract_info(url, download=False)
                TITLE = L[str('title')]
            number = 1
            embed = discord.Embed(color = 0xff9a9e) 
            embed.add_field(name = "> ```🌷신청하신 노래를 반복 재생 합니다.```", value = "``🌷일시정지 🌷다시듣기 🌷그만듣기를 사용하실 수 있습니다.``", inline = False)
            embed.set_footer(text = TITLE)
            await ctx.send(embed = embed)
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
