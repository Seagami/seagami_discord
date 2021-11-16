import discord
import m
from discord.ext import commands
from discord import Intents
from discord_slash.context import ComponentContext
from discord_slash import SlashCommand, SlashContext
from discord_slash.utils.manage_components import create_button, create_actionrow, create_select, create_select_option
from discord.channel import VoiceChannel
from youtube_dl import YoutubeDL
from discord import FFmpegPCMAudio

Seagami = commands.Bot(command_prefix='/', intents = Intents.all())
Slash = SlashCommand(Seagami, sync_commands = True)
number = 1

@Seagami.event
async def on_member_join(member):
    components_ = [create_button(label = "역할 받기", style = 4, custom_id = 'add_roles_')]
    action_row = create_actionrow(*components_)
    await Seagami.get_channel(885252729444905030).send(content = '``🌷새가미와 아이들에 오신 걸 환영해요. 역할을 받으면 서버를 이용할 수 있어요.``', components = [action_row])

@Slash.component_callback()
async def add_roles_(ctx: SlashContext):
    await ctx.defer(hidden = True)
    await ctx.author.add_roles(Seagami.get_guild(870543165004849152).get_role(870552731419566111))
    await ctx.reply(content = '``🌷역할이 지급되었습니다.``')
    
@Slash.slash(name="입장", description="음성채널로 이동합니다.", guild_ids=[870543165004849152])
async def in_voice(ctx: SlashCommand):
    if ctx.author.id == 493097612526747710:
        try:
            global VoiceChannel
            VoiceChannel = await ctx.author.voice.channel.connect()
        except:
            try:
                await VoiceChannel.move_to(ctx.author.voice.channel)
            except:
                return None
    else:
        pass

@Slash.slash(name="노래방", description="노래를 반복 재생할 수 있습니다.", guild_ids=[870543165004849152])
async def replay_voice(ctx: SlashCommand, 링크):
    if ctx.author.id == 493097612526747710:
        try:
            global number
            if ctx.author.bot:
                return None
            number = 1
            Listening_function.again(ctx, 링크)
        except:
            pass
    else:
        pass

class Listening_function():
    def again(ctx, 링크):
        global number
        global music_now
        A = {'format': 'bestaudio', 'noplaylist':'True'}
        B = {'before_options': '-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5', 'options': '-vn'}
        if number:
            with YoutubeDL(A) as youtube_dl:
                L = youtube_dl.extract_info(링크, download=False)
                URL = L['formats'][0]['url']
                if not VoiceChannel.is_playing():
                    VoiceChannel.play(FFmpegPCMAudio(URL, **B), after = lambda e: Listening_function.again(ctx, 링크))

@Slash.slash(name="그만듣기", description="재생을 종료합니다.", guild_ids=[870543165004849152])
async def button_stop(ctx):
    if ctx.author.id == 493097612526747710:
        global number
        if VoiceChannel.is_playing():
            VoiceChannel.stop()
            number = 0
        else:
            return None
    else:
        pass    

Seagami.run(m.sub_token)
