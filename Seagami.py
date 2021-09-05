import discord
import asyncio
import SeagamiCommandsListening
import SeagamiNotice
import SeagamiCharacter
from discord.ext import commands
from discord_buttons_plugin import *
from discord_components.client import DiscordComponents
from discord_slash import SlashCommand
from discord import Intents

token = "ODc1OTU4ODEzMzE5MTA2NjAw.YRdGNw.PEJaZghHmbhZUIq-chrPvip7ZNY"
seagami = commands.Bot(command_prefix='.', intents = Intents.default())
slash = SlashCommand(seagami, sync_commands=True)
button = ButtonsClient(seagami)

@seagami.event
async def on_ready():
    DiscordComponents(seagami)
    await seagami.change_presence(status=discord.Status.online)
    print('[알림]디스코드 봇 서비스가 시작되었습니다...', seagami.user.name)
    while True:
        if SeagamiNotice.a['title'] == SeagamiNotice.b['title']:
            print('')
        else:
            embed = discord.Embed(color = 0xff9a9e)
            embed.add_field(name = "```🌷로스트아크 공지사항```", value = "``🌷로스트아크 점검 시, 봇의 기능이 제한됩니다.``", inline = False)
            embed.add_field(name = f"```👑 {SeagamiNotice.a['title']}```", value = '``📕 추가 정보를 확인하려면 아래의 바로가기 버튼을 눌러주세요.``', inline = False)
            components_notice = [[Button(label = "바로가기", style = 5, url = f"{SeagamiNotice.a['Link']}")]]
            await seagami.get_channel(int(878004091505221643)).send(embed = embed, components = components_notice)
        await asyncio.sleep(335)

async def add_role(member):
    await member.add_roles(seagami.get_guild(int(870543165004849152)).get_role(int(870552731419566111)))
      
@seagami.event
async def on_member_join(member):
    message_ = "<@{}>".format(str(member.id))
    embed = discord.Embed(color = 0xff9a9e)
    embed.add_field(name = "```🌷환영해요.```", value = f"``🌷``{message_}``님, 새가미와 아이들에 오신 걸 환영합니다.``", inline = False)
    buttons = [Button(label = "역할 받기", style = 4, custom_id = "role")]
    await seagami.get_channel(int(879993490996600852)).send(embed = embed, components = buttons)
    interaction = await seagami.wait_for("button_click", check = lambda inter: inter.custom_id == "role")
    await interaction.send(content = "공격대 역할을 지급하였습니다.")
    await member.add_roles(seagami.get_guild(int(870543165004849152)).get_role(int(870552731419566111))) 

@slash.slash(
    name="입장",
    description="새가미 봇이 음성채널로 이동합니다.",
    guild_ids=[870543165004849152]
)
async def in_voice(ctx):
    if (ctx.channel.id == int(878003511961464883)):
        if ctx.author.bot:
            return None
        else:
            await SeagamiCommandsListening.commands_Listening.in_(ctx)
            await ctx.reply('새가미 봇이 음성채널로 이동하였습니다.')
            await asyncio.sleep(1)
            await ctx.message.delete()
    else:
        embed = discord.Embed(color = 0xff9a9e)
        embed.add_field(name = "```🌷경고```", value = "``해당 명령어는 노래 채널을 이용해 주시기 바랍니다.``", inline = False)
        await ctx.channel.send(embed = embed)

@slash.slash(
    name="퇴장",
    description="새가미 봇이 음성채널에서 퇴장합니다.",
    guild_ids=[870543165004849152]
)
async def out_voice(ctx):
    if (ctx.channel.id == int(878003511961464883)):
        if ctx.author.bot:
            return None
        else:
            await SeagamiCommandsListening.commands_Listening.out_(ctx)
            await ctx.reply('새가미 봇이 음성채널로 이동하였습니다.')
            await asyncio.sleep(1)
            await ctx.message.delete()
    else:
        embed = discord.Embed(color = 0xff9a9e)
        embed.add_field(name = "```🌷경고```", value = "``해당 명령어는 노래 채널을 이용해 주시기 바랍니다.``", inline = False)
        await ctx.channel.send(embed = embed)

@slash.slash(
    name="재생",
    description="노래를 재생합니다.",
    guild_ids=[870543165004849152]
)
async def play_voice(ctx, url):
    if (ctx.channel.id == int(878003511961464883)):
        await SeagamiCommandsListening.commands_Listening.play_(ctx, url)
        await ctx.reply('새가미 봇이 신청하신 노래를 1회 재생합니다.')
        await asyncio.sleep(1)
        await ctx.message.delete()
        embed = discord.Embed(color = 0xff9a9e) 
        embed.add_field(name = "```🌷신청하신 노래를 1회 재생 합니다.```", value = "``아래의 버튼을 눌러 👑명령어를 사용하실 수 있습니다.``", inline = False)
        buttons = [[Button(label = "일시 정지", style = 1, custom_id = "button_pause"), Button(label = "다시 듣기", style = 3, custom_id = "button_resume"), Button(label = "그만 듣기", style = 4, custom_id = "button_stop"), Button(label = "퇴장", style = 4, custom_id = "button_out")]]
        await ctx.send(embed = embed, components = buttons)  
    else:
        embed = discord.Embed(color = 0xff9a9e)
        embed.add_field(name = "```🌷경고```", value = "``해당 명령어는 노래 채널을 이용해 주시기 바랍니다.``", inline = False)
        await ctx.channel.send(embed = embed)

@slash.slash(
    name="반복재생",
    description="노래를 반복재생합니다.",
    guild_ids=[870543165004849152]
)
async def replay_voice(ctx, url):
    if (ctx.channel.id == int(878003511961464883)):
        await SeagamiCommandsListening.commands_Listening.replay_(ctx, url)
        await ctx.reply('새가미 봇이 신청하신 노래를 1회 재생합니다.')
        await asyncio.sleep(1)
        await ctx.message.delete()
        embed = discord.Embed(color = 0xff9a9e) 
        embed.add_field(name = "```🌷신청하신 노래를 반복 재생 합니다.```", value = "``아래의 버튼을 눌러 👑명령어를 사용하실 수 있습니다.``", inline = False)
        buttons = [[Button(label = "일시 정지", style = 1, custom_id = "button_pause"), Button(label = "다시 듣기", style = 3, custom_id = "button_resume"), Button(label = "그만 듣기", style = 4, custom_id = "button_stop"), Button(label = "퇴장", style = 4, custom_id = "button_out")]]
        await ctx.send(embed = embed, components = buttons)  
    else:
        embed = discord.Embed(color = 0xff9a9e)
        embed.add_field(name = "```🌷경고```", value = "``해당 명령어는 노래 채널을 이용해 주시기 바랍니다.``", inline = False)
        await ctx.channel.send(embed = embed)

@slash.slash(
    name="검색",
    description="캐릭터 정보를 검색 할 수 있습니다.",
    guild_ids=[870543165004849152]
)
async def 검색(ctx, name):
    if (ctx.channel.id == int(882916863779168267)):
        if ctx.author.bot:
            return None
        else:
            await SeagamiCharacter.search_info.info_(ctx, name)
            await ctx.reply('캐릭터 정보를 검색중 입니다.')
            await asyncio.sleep(1)
            await ctx.message.delete()
            if SeagamiCharacter.code['code'] != '100':
                embed = discord.Embed(color = 0xff9a9e)
                embed.add_field(name = f"> ```🌷{SeagamiCharacter.name_['name']}```", value = f"> ``🌷{SeagamiCharacter.class_info['class']}``", inline = False)
                embed.add_field(name = "```📕캐릭터 레벨```", value = f"``Lv. {SeagamiCharacter.Level_['Level'][8:]}``", inline = True)
                embed.add_field(name = "```📕원정대 레벨```", value = f"``Lv. {SeagamiCharacter.expedition_Level['expedition'][9:]}``", inline = True)
                embed.add_field(name = "```📕아이템 레벨```", value = f"``Lv. {SeagamiCharacter.item_Level['item_Level'][12:]}``", inline = True)
                embed.add_field(name = "> ```🔯특성```", value = "> ``🔯펫 효과가 적용 된 특성입니다.``", inline = False)
                embed.add_field(name = "```🔯치명```", value = f"``{SeagamiCharacter.ability_battle['ability_battle1']}``", inline = True)
                embed.add_field(name = "```🔯특화```", value = f"``{SeagamiCharacter.ability_battle['ability_battle3']}``", inline = True)
                embed.add_field(name = "```🔯제압```", value = f"``{SeagamiCharacter.ability_battle['ability_battle5']}``", inline = True)
                embed.add_field(name = "```🔯신속```", value = f"``{SeagamiCharacter.ability_battle['ability_battle7']}``", inline = True)
                embed.add_field(name = "```🔯인내```", value = f"``{SeagamiCharacter.ability_battle['ability_battle9']}``", inline = True)
                embed.add_field(name = "```🔯숙련```", value = f"``{SeagamiCharacter.ability_battle['ability_battle11']}``", inline = True)
                embed.add_field(name = "> ```👑각인```", value = "> ``👑현재 사용중인 각인입니다.``", inline = False)
                try:
                    for count in range(8):
                        embed.add_field(name = "```👑각인```", value = f"``{SeagamiCharacter.ability_engrave[f'ability_engrave{count}']}``", inline = True)
                except:
                    components = [[Button(style = 5 , label = "바로가기", url = f'https://lostark.game.onstove.com/Profile/Character/{name}')]]
                    await ctx.send(embed = embed, components = components)
            else:
                embed = discord.Embed(color = 0xff9a9e)
                embed.add_field(name = "```🌷로스트아크 점검```", value = "``현재 로스트아크 점검 중 입니다.``", inline = False)
                await seagami.get_channel(int(882916863779168267)).send(embed = embed)
                SeagamiCharacter.code['code'] = '200'          
    else:
        embed = discord.Embed(color = 0xff9a9e)
        embed.add_field(name = "```🌷경고```", value = "``해당 명령어는 검색 채널을 이용해 주시기 바랍니다.``", inline = False)
        await ctx.channel.send(embed = embed)

@button.click
async def button_pause(ctx):
    await SeagamiCommandsListening.commands_Listening.pause_()
    await ctx.reply('노래가 일시 정지 되었습니다.')

@button.click
async def button_resume(ctx):
    await SeagamiCommandsListening.commands_Listening.resume_()
    await ctx.reply('노래가 다시 재생 되고 있습니다.')      

@button.click
async def button_stop(ctx):
    await SeagamiCommandsListening.commands_Listening.stop_()  
    await ctx.reply('재생중인 노래를 종료 하였습니다.')

@button.click
async def button_out(ctx):
    await SeagamiCommandsListening.commands_Listening.out_()  
    await ctx.reply('새가미 봇이 음성채널에서 퇴장하였습니다.')

seagami.run(token)
