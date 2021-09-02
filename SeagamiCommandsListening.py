import discord
from discord.channel import VoiceChannel
from youtube_dl import YoutubeDL
from discord import FFmpegPCMAudio


number = 1


class commands_Listening:
    async def 입장_(ctx):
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
    

    async def 퇴장_(ctx):
        if ctx.author.bot:
            return None
        try:
            await VoiceChannel.disconnect()
        except:
            return None


    async def 재생_(ctx, url):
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
            embed.add_field(name = "> 신청하신 노래를 1회 재생 합니다.", value = ":heart_decoration:일시정지 :heart_decoration:다시듣기 :heart_decoration:그만듣기를 사용하실 수 있습니다.", inline = False)
            embed.set_footer(text = TITLE)
            await ctx.send(embed = embed)
            VoiceChannel.play(discord.FFmpegPCMAudio(URL, **B))


    async def 일시정지_(ctx):
        if ctx.author.bot:
            return None
        if VoiceChannel.is_playing():
            VoiceChannel.pause()
            await ctx.send(embed = discord.Embed(description = "> :heart_decoration: 재생중인 노래를 일시정지 했습니다.", color = 0xff9a9e))
        else:
            await ctx.send(embed = discord.Embed(description = "> :heart_decoration: 지금은 노래가 재생되지 않고 있습니다.", color = 0xff9a9e))


    async def 다시듣기_(ctx):
        if ctx.author.bot:
            return None
        try:
            VoiceChannel.resume()
        except:
            await ctx.send(embed = discord.Embed(description = "> :heart_decoration: 지금은 노래가 재생되지 않고 있습니다.", color = 0xff9a9e))
        else:
            await ctx.send(embed = discord.Embed(description = "> :heart_decoration: 일시정지된 노래를 다시 재생했습니다.", color = 0xff9a9e))


    async def 그만듣기_(ctx):
        global number
        if ctx.author.bot:
            return None
        if VoiceChannel.is_playing():
            VoiceChannel.stop()
            number = 0
            await ctx.send(embed = discord.Embed(description = "> :heart_decoration: 재생중인 노래를 종료했습니다.", color = 0xff9a9e))
        else:
            await ctx.send(embed = discord.Embed(description = "> :heart_decoration: 지금은 노래가 재생되지 않고 있습니다.", color = 0xff9a9e))


    async def 반복재생_(ctx, url):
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
            embed.add_field(name = "> 신청하신 노래를 반복 재생 합니다.", value = ":heart_decoration:일시정지 :heart_decoration:다시듣기 :heart_decoration:그만듣기를 사용하실 수 있습니다.", inline = False)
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
