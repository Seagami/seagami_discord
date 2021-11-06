import discord
import m
from discord.ext import commands
from discord import Intents
from discord_slash.context import ComponentContext
from discord_slash import SlashCommand, SlashContext
from discord_slash.utils.manage_components import create_button, create_actionrow, create_select, create_select_option

Seagami = commands.Bot(command_prefix='/', intents = Intents.all())
Slash = SlashCommand(Seagami, sync_commands = True)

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

@Slash.slash(name="관리도구", description="서버 주인 혹은 관리자만 사용 가능 합니다.", guild_ids= [870543165004849152])
async def help_(ctx: SlashContext):
    await ctx.defer(hidden=False)
    embed = discord.Embed(color = 0x2F3136)
    embed.add_field(name = f"> ``🌷11월 3일(수)~11월 9일(화) 군단장 일정``", value = f"> ``🌷시간/요일은 변경될 수 있습니다.``", inline = False)
    embed.add_field(name = f"``🌷10월 5일(금) 오후 11시``", value = f"``🌷발탄/비아키스(하드) / 🌷노말 군단장 / 🌷아르고스``", inline = False)
    embed.add_field(name = f"``🌷10월 5일(토) 오후 5시``", value = f"``🎺쿠크세이튼(노말) 1~3관문``", inline = False)
    embed.add_field(name = f"``🌷10월 5일(토) 오후 8시``", value = f"``🔯아브렐슈드(노말) 1~6관문``", inline = False)
    await ctx.send(embed = embed)

Seagami.run(m.sub_token)
