import discord
import asyncio
import Seagami_
from discord import Intents
from discord.ext import commands

Seagami = commands.Bot(command_prefix='/', intents = Intents.all())

@Seagami.event
async def on_member_join(member):
    embed = discord.Embed(color = 0x2F3136)
    embed.add_field(name = "``🌷새가미와 아이들에 오신 걸 환영해요.``", value = "``잠시 후, 자동으로 공격대 역할이 부여됩니다.``", inline = True)
    await Seagami.get_channel(885252729444905030).send(embed = embed)
    await asyncio.sleep(10)
    await member.add_roles(Seagami.get_guild(870543165004849152).get_role(870552731419566111))

Seagami.run(Seagami_.Token_)
