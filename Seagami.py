import discord
import asyncio
import random
import SeagamiNotice
import SeagamiCharacter
import SeagamiCollection
from discord.ext import commands
from discord_slash import SlashCommand, SlashContext
from discord import Intents
from discord_slash.utils.manage_components import create_button, create_actionrow
from discord_slash.context import ComponentContext

token = "ODc1OTU4ODEzMzE5MTA2NjAw.YRdGNw.PEJaZghHmbhZUIq-chrPvip7ZNY"
seagami = commands.Bot(command_prefix='/', intents = Intents.all())
slash = SlashCommand(seagami, sync_commands = True)

@seagami.event
async def on_ready():
    await seagami.change_presence(status=discord.Status.online)
    print('[알림]디스코드 봇 서비스가 시작되었어요...', seagami.user.name)
    while True:
        channel_name = '공지'
        channel_name_1 = '알림'
        for guild in seagami.guilds:
            for channel in guild.text_channels:
                try:
                    if channel_name in channel.name or channel_name_1 in channel.name:
                        if SeagamiNotice.a['title'] == SeagamiNotice.b['title']:
                            return None
                        else:
                            embed = discord.Embed(color = 0x2F3136)
                            embed.add_field(name = "```🌷로스트아크 공지사항```", value = "``🌷로스트아크 점검 시, 새가미의 일부 기능을 사용할 수 없어요.``", inline = False)
                            embed.add_field(name = f"```👑 {SeagamiNotice.a['title']}```", value = '``📕 추가 정보를 확인하려면 아래의 바로가기 버튼을 눌러주세요.``', inline = False)
                            components_notice = [create_button(label = "바로가기", style = 5, url = f"{SeagamiNotice.a['Link']}")]
                            action_row = create_actionrow(*components_notice)
                            await channel.send(embed = embed, components = [action_row])
                except Exception:
                    continue
                else:
                    break
        await asyncio.sleep(335)
        
@slash.slash(name="주사위", description="새가미가 주사위를 던져서 결과를 알려드립니다.")
async def random_select(ctx: SlashContext):
    await ctx.defer(hidden=False)
    number_select = random.randrange(1,8)
    if number_select == 7:
        seagami_m = await ctx.reply('``🌷주사위를 던져 숫자 7이(가) 나왔어요!!!``')
        await asyncio.sleep(1.5)
        await seagami_m.edit(content = '``🌷헤헷...``')
    else:
        await ctx.reply('``🌷주사위를 던져 숫자 {}이(가) 나왔어요!!!``'.format(number_select))        

@slash.slash(name="검색", description="새가미가 캐릭터 정보를 검색 해드려요!")
async def search_(ctx: SlashContext, 캐릭터명):
    await ctx.defer(hidden=False)
    await SeagamiCharacter.search_info.info_(ctx, 캐릭터명)
    if SeagamiCharacter.code['code'] != '100':
        embed = discord.Embed(color = 0x2F3136)
        embed.add_field(name = f"> ```🌷{SeagamiCharacter.name_['name']}```", value = f"> ``🌷{SeagamiCharacter.class_info['class']}``", inline = False)
        embed.add_field(name = "```📕캐릭터 레벨```", value = f"``Lv. {SeagamiCharacter.Level_['Level'][8:]}``", inline = True)
        embed.add_field(name = "```📕원정대 레벨```", value = f"``Lv. {SeagamiCharacter.expedition_Level['expedition'][9:]}``", inline = True)
        embed.add_field(name = "```📕아이템 레벨```", value = f"``Lv. {SeagamiCharacter.item_Level['item_Level'][12:]}``", inline = True)
        embed.add_field(name = "> ```🔯특성```", value = "> ``🔯펫 효과가 적용 된 특성이에요.``", inline = False)
        embed.add_field(name = "```🔯치명```", value = f"``{SeagamiCharacter.ability_battle['ability_battle1']}``", inline = True)
        embed.add_field(name = "```🔯특화```", value = f"``{SeagamiCharacter.ability_battle['ability_battle3']}``", inline = True)
        embed.add_field(name = "```🔯제압```", value = f"``{SeagamiCharacter.ability_battle['ability_battle5']}``", inline = True)
        embed.add_field(name = "```🔯신속```", value = f"``{SeagamiCharacter.ability_battle['ability_battle7']}``", inline = True)
        embed.add_field(name = "```🔯인내```", value = f"``{SeagamiCharacter.ability_battle['ability_battle9']}``", inline = True)
        embed.add_field(name = "```🔯숙련```", value = f"``{SeagamiCharacter.ability_battle['ability_battle11']}``", inline = True)
        embed.add_field(name = "> ```👑각인```", value = "> ``👑현재 사용중인 각인이에요.``", inline = False)
        try:
            for count in range(8):
                embed.add_field(name = "```👑각인```", value = f"``{SeagamiCharacter.ability_engrave[f'ability_engrave{count}']}``", inline = True)
        except:
            components_ = [create_button(label = "바로가기", style = 5, url = f'https://lostark.game.onstove.com/Profile/Character/{캐릭터명}')]
            action_row = create_actionrow(*components_)
            await ctx.reply(embed = embed, components = [action_row])
    else:
        await ctx.reply('``🌷현재 로스트아크가 점검중 인 것 같아요..``')
        SeagamiCharacter.code['code'] = '200'
        
@slash.slash(name="수집품", description="새가미가 캐릭터의 수집품 정보를 검색 해드려요!")
async def search_c(ctx: SlashContext, 캐릭터명):
    await ctx.defer(hidden=False)
    await SeagamiCollection.search_c_info.info_c(ctx, 캐릭터명)
    if SeagamiCharacter.code['code'] != '100':
        embed = discord.Embed(color = 0x2F3136)
        embed.add_field(name = f"> ```🌷{캐릭터명}```", value = f"> ``🌷해당 캐릭터의 수집품 검색 결과에요!``", inline = False)
        embed.add_field(name = "```🌷섬의 마음```", value = f"``{SeagamiCollection.heart_counts['heart_'][9:]} / 94개``", inline = True)
        embed.add_field(name = "```🌷오르페우스의 별```", value = f"``{SeagamiCollection.star_counts['count'][12:]} / 7개``", inline = True)
        embed.add_field(name = "```🌷거인의 심장```", value = f"``{SeagamiCollection.heart_1_counts['count'][10:]} / 15개``", inline = True)
        embed.add_field(name = "```🌷위대한 미술품```", value = f"``{SeagamiCollection.art_counts['count'][11:]} / 54개``", inline = True)
        embed.add_field(name = "```🌷모코코 씨앗```", value = f"``{SeagamiCollection.seed_counts['count'][10:]} / 1238개``", inline = True)
        embed.add_field(name = "```🌷항해 모험물```", value = f"``{SeagamiCollection.adventure_counts['count'][10:]} / 47개``", inline = True)
        embed.add_field(name = "```🌷세계수의 잎```", value = f"``{SeagamiCollection.leaf_counts['count'][10:]} / 61개``", inline = True)
        embed.add_field(name = "```🌷이그네아의 징표```", value = f"``{SeagamiCollection.world_counts['count'][12:]} / 14개``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        components_c = [create_button(label = "바로가기", style = 5, url = f'https://lostark.game.onstove.com/Profile/Character/{캐릭터명}')]
        action_row = create_actionrow(*components_c)
        await ctx.reply(embed = embed, components = [action_row])
    else:
        await ctx.reply('``🌷현재 로스트아크가 점검중 인 것 같아요..``')
        SeagamiCollection.code['code'] = '200'

@slash.slash(name="도움말", description="새가미의 도움말을 볼 수 있어요!")
async def help_(ctx: SlashContext):
    await ctx.defer(hidden=False)
    number = []
    for guild in seagami.guilds:
        number.append(guild.name)
    server = len(number)
    embed = discord.Embed(color = 0x2F3136)
    embed.add_field(name = f"> ``🌷새가미 봇 개발자``", value = f"> ``🌷유나#2863``", inline = True)
    embed.add_field(name = "> ``🌷함께 하는 서버``", value = f"> ``🌷{server}개``", inline = True)
    embed.add_field(name = "> ``🌷사용 가능 명령어``", value = f"> ``🌷" + " / 를 입력하세요.``", inline = True)
    embed.add_field(name = "``🌷새가미 봇은 지속적으로 천천히 업데이트 될 예정이에요.``", value = "``🌷버그나 문의 사항은 봇 개발자에게 연락주세요.``", inline = False)
    embed.add_field(name = "``🌷로스트아크 공지사항 알림 설정``", value = "``🌷해당 채널명에 알림 혹은 공지 라는 단어가 포함되어 있어야 해요..``", inline = False)
    components_new = [create_button(label = "좋아요!", style = 1, custom_id = 'love')]
    action_row = create_actionrow(*components_new)
    await ctx.reply(embed = embed, components = [action_row])
 
@slash.component_callback()
async def love(ctx: ComponentContext):
    await ctx.defer(hidden=True)
    await ctx.reply(content="안녕<@{}>! 새가미를 잘 부탁해!".format(ctx.author.id))

seagami.run(token)
