import discord
from discord.channel import VoiceChannel
from youtube_dl import YoutubeDL
from discord import FFmpegPCMAudio
from discord_components import ComponentsBot, Button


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
            embed = discord.Embed(color = 0xff9a9e) 
            embed.add_field(name = "> ```🌷신청하신 노래를 1회 재생 합니다.```", value = "``아래의 버튼을 눌러 🌷일시정지 🌷다시듣기 🌷그만듣기를 사용하실 수 있습니다.``", inline = False)
            buttons = [[Button(label = "일시 정지", style = 1, custom_id = "1"), Button(label = "다시 듣기", style = 3, custom_id = "2"), Button(label = "그만 듣기", style = 4, custom_id = "3")]]
            await ctx.send(embed = embed, components = buttons)
            VoiceChannel.play(discord.FFmpegPCMAudio(URL, **B))
            
            interaction = await seagami.wait_for("button_click", check = lambda inter: inter.custom_id == "1")
            await commands_Listening.pause_(ctx)
            await interaction.send(content = "재생중인 노래를 일시 정지 하였습니다.")

            interaction = await seagami.wait_for("button_click", check = lambda inter: inter.custom_id == "2")
            await commands_Listening.resume_(ctx)
            await interaction.send(content = "일시 정지된 노래를 다시 재생합니다.")

            interaction = await seagami.wait_for("button_click", check = lambda inter: inter.custom_id == "3")
            await commands_Listening.stop_(ctx)
            await interaction.send(content = "재생 중인 노래를 종료 합니다.")

    async def pause_(ctx):
        if ctx.author.bot:
            return None
        if VoiceChannel.is_playing():
            VoiceChannel.pause()
        else:
            pass


    async def resume_(ctx):
        if ctx.author.bot:
            return None
        try:
            VoiceChannel.resume()
        except:
            pass


    async def stop_(ctx):
        global number
        if ctx.author.bot:
            return None
        if VoiceChannel.is_playing():
            VoiceChannel.stop()
            number = 0
        else:
            pass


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
            embed = discord.Embed(color = 0xff9a9e) 
            embed.add_field(name = "> ```🌷신청하신 노래를 1회 재생 합니다.```", value = "``아래의 버튼을 눌러 🌷일시정지 🌷다시듣기 🌷그만듣기를 사용하실 수 있습니다.``", inline = False)
            buttons = [[Button(label = "일시 정지", style = 1, custom_id = "1"), Button(label = "다시 듣기", style = 3, custom_id = "2"), Button(label = "그만 듣기", style = 4, custom_id = "3")]]
            await ctx.send(embed = embed, components = buttons)
            
            interaction = await seagami.wait_for("button_click", check = lambda inter: inter.custom_id == "1")
            await commands_Listening.pause_(ctx)
            await interaction.send(content = "재생중인 노래를 일시 정지 하였습니다.")

            interaction = await seagami.wait_for("button_click", check = lambda inter: inter.custom_id == "2")
            await commands_Listening.resume_(ctx)
            await interaction.send(content = "일시 정지된 노래를 다시 재생합니다.")

            interaction = await seagami.wait_for("button_click", check = lambda inter: inter.custom_id == "3")
            await commands_Listening.stop_(ctx)
            await interaction.send(content = "재생 중인 노래를 종료 합니다.")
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
