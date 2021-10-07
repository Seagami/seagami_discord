import discord
import Seagami_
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

Seagami.run(Seagami_.Token_)
