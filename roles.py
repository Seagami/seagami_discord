import discord
import random
from discord import Intents
from discord.ext import commands
from discord_slash import *
from discord_slash.utils.manage_components import *

Seagami = commands.Bot(command_prefix='/', intents = Intents.all())
Slash = SlashCommand(Seagami, sync_commands = True)
m = []
n = {}

@Slash.slash(name="역할", description="서버 주인 혹은 관리자만 사용 가능 합니다.", guild_ids= [870543165004849152])
async def roles_(ctx: SlashContext):
    if ctx.author.id == 493097612526747710:
        components_ = [create_button(label = "역할 받기", style = 3, custom_id = 'add_roles_')]
        action_row = create_actionrow(*components_)
        await Seagami.get_channel(885252729444905030).send(content = '<:line1:910521407966961664><:line1:910521407966961664><:line1:910521407966961664> **역할 부여 안내** <:line1:910521407966961664><:line1:910521407966961664><:line1:910521407966961664>\n\n\n<:line1:910521407966961664> 서버 이용을 위해서는 역할을 부여 받아야 합니다.\n\n<:line1:910521407966961664> 아래의 ``역할 받기`` 버튼을 눌러주세요.', components = [action_row])
    else:
        return None

@Slash.component_callback()
async def add_roles_(ctx: SlashContext):
    await ctx.defer(hidden = True)
    await ctx.author.add_roles(Seagami.get_guild(870543165004849152).get_role(870552731419566111))
    await ctx.reply(content = '<:line1:910521407966961664> ``🍭공격대 역할이 지급되었습니다. 그래도 채널이 보이지 않을 경우,\n디스코드를 새로고침(컨트롤 + R) 해주세요.``')

@Slash.slash(name="추첨", description="원하는 목록에서 랜덤으로 추첨을 진행합니다.", guild_ids= [870543165004849152])
async def random_select(ctx: SlashContext, 추첨자):
    await ctx.defer(hidden = False)
    for e in 추첨자.split(sep = ','):
        m.append(e)
    components_ = [create_button(label = "진행 하기", style = 3, custom_id = 'continue_')]
    row = create_actionrow(*components_)
    await ctx.send(f'``🌷현재 추첨 대상자는 아래와 같습니다.\n{m}\n올바른지 확인하고 다음 단계를 진행 해주세요.``', components = [row])

@Slash.component_callback()
async def continue_(ctx: SlashContext):
    b = random.sample(m, 3)
    c1 = random.choice(b)
    n['1st'] = c1
    b.remove(c1)
    c2 = random.choice(b)
    n['2nd'] = c2
    b.remove(c2)
    c3 = random.choice(b)
    n['3rd'] = c3
    b.remove(c3)
    m.clear()
    components_ = [
        create_button(label = "1등", style = 3, custom_id = '_1st'),
        create_button(label = "2등", style = 3, custom_id = '_2nd'),
        create_button(label = "3등", style = 3, custom_id = '_3rd')
        ]
    row = create_actionrow(*components_)
    await ctx.send(f'``🌷아래의 버튼을 누르면, 바로 추첨이 시작됩니다.``', components = [row])

@Slash.component_callback()
async def _1st(ctx: SlashContext):
    try:
        await ctx.send(f'``🌷1등은 {n["1st"]}님 입니다. 축하해주세요!``')
        del n['1st']
    except:
        await ctx.send(f'``🌷이미 추첨이 진행되었습니다.``')

@Slash.component_callback()
async def _2nd(ctx: SlashContext):
    try:
        await ctx.send(f'``🌷2등은 {n["2nd"]}님 입니다. 축하해주세요!``')
        del n['2nd']
    except:
        await ctx.send(f'``🌷이미 추첨이 진행되었습니다.``')

@Slash.component_callback()
async def _3rd(ctx: SlashContext):
    try:
        await ctx.send(f'``🌷3등은 {n["3rd"]}님 입니다. 축하해주세요!``')
        del n['3rd']
    except:
        await ctx.send(f'``🌷이미 추첨이 진행되었습니다.``')

    

Seagami.run('ODc3OTc0MjM3MzUxMTQ5NTc4.YR6bOg.I9kxogx5clpgWfo0m-VNcUzy7DY')
