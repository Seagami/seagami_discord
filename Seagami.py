import discord
import asyncio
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

@slash.slash(name="검색", description="캐릭터 정보를 검색 할 수 있습니다.")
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

seagami.run(token)
