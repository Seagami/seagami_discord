import discord
import asyncio
import SeagamiCommandsListening
import SeagamiNotice
import SeagamiCharacter
from discord.ext import commands
from discord_slash import SlashCommand, SlashContext
from discord import Intents
from discord_slash.utils.manage_components import create_button, create_actionrow
from discord_slash.context import ComponentContext

token = "ODc1OTU4ODEzMzE5MTA2NjAw.YRdGNw.PEJaZghHmbhZUIq-chrPvip7ZNY"
seagami = commands.Bot(command_prefix='.', intents = Intents.all())
slash = SlashCommand(seagami, sync_commands = True)

@seagami.event
async def on_ready():
    await seagami.change_presence(status=discord.Status.online)
    print('[알림]디스코드 봇 서비스가 시작되었습니다...', seagami.user.name)
    while True:
        if SeagamiNotice.a['title'] == SeagamiNotice.b['title']:
            return
        else:
            embed = discord.Embed(color = 0x2F3136)
            embed.add_field(name = "```🌷로스트아크 공지사항```", value = "``🌷로스트아크 점검 시, 봇의 기능이 제한됩니다.``", inline = False)
            embed.add_field(name = f"```👑 {SeagamiNotice.a['title']}```", value = '``📕 추가 정보를 확인하려면 아래의 바로가기 버튼을 눌러주세요.``', inline = False)
            components_notice = [create_button(label = "바로가기", style = 5, url = f"{SeagamiNotice.a['Link']}")]
            action_row = create_actionrow(*components_notice)
            await seagami.get_channel(int(878004091505221643)).send(embed = embed, components = [action_row])
        await asyncio.sleep(335)
      
@seagami.event
async def on_member_join(member):
    message_ = "<@{}>".format(str(member.id))
    embed = discord.Embed(color = 0x2F3136)
    embed.add_field(name = "```🌷환영해요.```", value = f"``🌷``{message_}``님, 새가미와 아이들에 오신 걸 환영합니다.``", inline = False)
    components_role = [create_button(label = "역할받기", style = 3, custom_id = "button_role")]
    action_row = create_actionrow(*components_role)
    await seagami.get_channel(int(879993490996600852)).send(embed = embed, components = [action_row])

@slash.slash(name="입장", description="새가미 봇이 음성채널로 이동합니다.", guild_ids=[870543165004849152])
async def in_voice(ctx: SlashContext):
    try:
        if (ctx.channel.id == int(878003511961464883)):
            await SeagamiCommandsListening.commands_Listening.in_(ctx)
            embed = discord.Embed(color = 0x2F3136)
            embed.add_field(name = "``🌷새가미 봇이 음성채널로 입장하였습니다.``", value = "``🌷SlashCommand로 명령어를 사용하실 수 있습니다.``", inline = False)
            await ctx.reply(embed = embed)
    except:
        embed = discord.Embed(color = 0x2F3136)
        embed.add_field(name = "``🌷경고``", value = "``🌷해당 명령어는 이 채널에서 사용할 수 없습니다.``", inline = False)
        await ctx.reply(embed = embed)

@slash.slash(name="퇴장", description="새가미 봇이 음성채널에서 퇴장합니다.", guild_ids=[870543165004849152])
async def out_voice(ctx: SlashContext):
    try:
        if (ctx.channel.id == int(878003511961464883)):
            await SeagamiCommandsListening.commands_Listening.out_(ctx)
            embed = discord.Embed(color = 0x2F3136)
            embed.add_field(name = "``🌷새가미 봇이 음성채널에서 퇴장하였습니다.``", value = "``🌷SlashCommand로 명령어를 사용하실 수 있습니다.``", inline = False)
            await ctx.reply(embed = embed)
    except:
        embed = discord.Embed(color = 0x2F3136)
        embed.add_field(name = "``🌷경고``", value = "``🌷해당 명령어는 이 채널에서 사용할 수 없습니다.``", inline = False)
        await ctx.reply(embed = embed)

@slash.slash(name="재생", description="새가미 봇을 통해 노래를 재생할 수 있습니다.", guild_ids=[870543165004849152])
async def play_voice(ctx: SlashContext, 링크):
    try:
        if (ctx.channel.id == int(878003511961464883)):
            await SeagamiCommandsListening.commands_Listening.play_(ctx, 링크)
            embed = discord.Embed(color = 0x2F3136)
            embed.add_field(name = "``🌷신청하신 노래를 반복재생 합니다.``", value = "``🌷버튼을 통해 명령어를 사용하실 수 있습니다.``", inline = False)
            components_s = [
                create_button(label = "일시정지", style = 1, custom_id = "button_pause"),
                create_button(label = "다시듣기", style = 3, custom_id = "button_resume"),
                create_button(label = "그만듣기", style = 4, custom_id = "button_stop")
            ]
            action_row = create_actionrow(*components_s)
            await ctx.reply(embed = embed, components = [action_row])
    except:
        embed = discord.Embed(color = 0x2F3136)
        embed.add_field(name = "``🌷경고``", value = "``🌷해당 명령어는 이 채널에서 사용할 수 없습니다.``", inline = False)
        await ctx.reply(embed = embed)

@slash.slash(name="반복재생", description="새가미 봇을 통해 노래를 반복 재생할 수 있습니다.", guild_ids=[870543165004849152])
async def replay_voice(ctx: SlashContext, 링크):
    try:
        if (ctx.channel.id == int(878003511961464883)):
            await SeagamiCommandsListening.commands_Listening.replay_(ctx, 링크)
            embed = discord.Embed(color = 0x2F3136)
            embed.add_field(name = "``🌷신청하신 노래를 반복재생 합니다.``", value = "``🌷버튼을 통해 명령어를 사용하실 수 있습니다.``", inline = False)
            components_s = [
                create_button(label = "일시정지", style = 1, custom_id = "button_pause"),
                create_button(label = "다시듣기", style = 3, custom_id = "button_resume"),
                create_button(label = "그만듣기", style = 4, custom_id = "button_stop")
            ]
            action_row = create_actionrow(*components_s)
            await ctx.reply(embed = embed, components = [action_row])
    except:
        embed = discord.Embed(color = 0x2F3136)
        embed.add_field(name = "``🌷경고``", value = "``🌷해당 명령어는 이 채널에서 사용할 수 없습니다.``", inline = False)
        await ctx.reply(embed = embed)

@slash.slash(name="검색", description="캐릭터 정보를 검색 할 수 있습니다.", guild_ids=[870543165004849152])
async def search_(ctx: SlashContext, 캐릭터명):
    if (ctx.channel.id == int(882916863779168267)):
            await SeagamiCharacter.search_info.info_(ctx, 캐릭터명)
            if SeagamiCharacter.code['code'] != '100':
                embed = discord.Embed(color = 0x2F3136)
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
                    components_ = [create_button(label = "바로가기", style = 5, url = f'https://lostark.game.onstove.com/Profile/Character/{캐릭터명}')]
                    action_row = create_actionrow(*components_)
                    await ctx.reply(embed = embed, components = [action_row])
            else:
                await ctx.reply('``🌷``로스트아크 점검 중 입니다.')
                SeagamiCharacter.code['code'] = '200'          
    else:
        await ctx.reply('해당 명령어는 여기서 사용할 수 없습니다.')

@slash.component_callback()
async def button_pause(ctx: ComponentContext):
    await SeagamiCommandsListening.commands_Listening.pause_()
    await ctx.reply('``🌷``노래가 일시 정지 되었습니다.')

@slash.component_callback()
async def button_resume(ctx: ComponentContext):
    await SeagamiCommandsListening.commands_Listening.resume_()
    await ctx.reply('``🌷``노래가 다시 재생 되고 있습니다.')      

@slash.component_callback()
async def button_stop(ctx: ComponentContext):
    await SeagamiCommandsListening.commands_Listening.stop_()  
    await ctx.reply('``🌷``재생중인 노래를 종료 하였습니다.')

@slash.component_callback()
async def button_role(ctx: ComponentContext, member):
    await member.add_roles(seagami.get_guild(int(870543165004849152)).get_role(int(870552731419566111))) 
    await ctx.reply('``🌷``공격대 역할이 지급되었습니다.')

seagami.run(token)
