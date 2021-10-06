import discord
import asyncio
import pickle
import random
import os
import datetime
import Seagami_
import Seagami_notice
import Seagami_character
import Seagami_collection
from discord import Intents
from discord.ext import commands
from discord_slash.context import ComponentContext
from discord_slash import SlashCommand, SlashContext
from discord_slash.utils.manage_components import create_button, create_actionrow, create_select, create_select_option

Token = Seagami_.Token
Seagami = commands.Bot(command_prefix='/', intents = Intents.all())
Slash = SlashCommand(Seagami, sync_commands = True)

@Seagami.event
async def on_ready():
    await Seagami.change_presence(status=discord.Status.online)
    print('[알림]{}가 시작되었어요...'.format(Seagami.user.name))
    while True:
        try:
            with open('data_notice_after.bin', 'rb') as f:
                data_notice_after = pickle.load(f)
            with open('data_notice_before.bin', 'rb') as f:
                data_notice_before = pickle.load(f)
            with open('data_channel.bin', 'rb') as f:
                text_channels_ = pickle.load(f)
            for channels in text_channels_:
                    try:
                        if data_notice_after['title'] == data_notice_before['title']:
                            pass
                        else:
                            embed = discord.Embed(color = 0x2F3136)
                            embed.add_field(name = "```🌷로스트아크 공지사항```", value = "``🌷로스트아크 점검 시, 새가미의 일부 기능을 사용할 수 없어요.``", inline = False)
                            embed.add_field(name = f"```👑{data_notice_after['title']}```", value = '``📕추가 정보를 확인하려면 아래의 바로가기 버튼을 눌러주세요.``', inline = False)
                            components_notice = [create_button(label = "바로가기", style = 5, url = f"{data_notice_after['Link']}")]
                            action_row = create_actionrow(*components_notice)
                            await Seagami.get_channel(channels).send(embed = embed, components = [action_row])
                    except Exception:
                        continue
        except Exception:
            pass
        with open('data_notice_before.bin', 'wb') as f:
            pickle.dump(data_notice_after, f)
        await asyncio.sleep(150)
        
@Slash.slash(name="주사위", description="새가미가 주사위를 던져서 결과를 알려드립니다.")
async def random_select(ctx: SlashContext):
    await ctx.defer(hidden = False)
    number_select = random.randrange(1,8)
    if number_select == 7:
        Seagami_random = await ctx.reply('``🌷주사위를 던져 숫자 7이(가) 나왔어요!!!``')
        await asyncio.sleep(2)
        await Seagami_random.edit(content = '``🌷헤헷...``')
    else:
        await ctx.reply('``🌷주사위를 던져 숫자 {}이(가) 나왔어요!!!``'.format(number_select))        

@Slash.slash(name="검색", description="새가미가 캐릭터 정보를 검색 해드려요!")
async def search_(ctx: SlashContext, 캐릭터명):
    await ctx.defer(hidden = False)
    with open('data_channel_c.bin', 'rb') as f:
        channel_c = pickle.load(f)
    if ctx.channel.id in channel_c:
        await Seagami_character.search_info.info_(ctx, 캐릭터명)
        if Seagami_.code['code'] == '200':
            embed = discord.Embed(color = 0x2F3136)
            embed.add_field(name = f"> ```🌷{Seagami_.name_['name']}```", value = f"> ``🌷{Seagami_.class_info['class']}``", inline = False)
            embed.add_field(name = "```📕캐릭터 레벨```", value = f"``Lv. {Seagami_.Level_['Level'][8:]}``", inline = True)
            embed.add_field(name = "```📕원정대 레벨```", value = f"``Lv. {Seagami_.expedition_Level['expedition'][9:]}``", inline = True)
            embed.add_field(name = "```📕아이템 레벨```", value = f"``Lv. {Seagami_.item_Level['item_Level'][12:]}``", inline = True)
            embed.add_field(name = "> ```🔯특성```", value = "> ``🔯펫 효과가 적용 된 특성이에요.``", inline = False)
            embed.add_field(name = "```🔯치명```", value = f"``{Seagami_.ability_battle['ability_battle1']}``", inline = True)
            embed.add_field(name = "```🔯특화```", value = f"``{Seagami_.ability_battle['ability_battle3']}``", inline = True)
            embed.add_field(name = "```🔯제압```", value = f"``{Seagami_.ability_battle['ability_battle5']}``", inline = True)
            embed.add_field(name = "```🔯신속```", value = f"``{Seagami_.ability_battle['ability_battle7']}``", inline = True)
            embed.add_field(name = "```🔯인내```", value = f"``{Seagami_.ability_battle['ability_battle9']}``", inline = True)
            embed.add_field(name = "```🔯숙련```", value = f"``{Seagami_.ability_battle['ability_battle11']}``", inline = True)
            embed.add_field(name = "> ```👑각인```", value = "> ``👑현재 사용중인 각인이에요.``", inline = False)
            try:
                for count in range(8):
                    embed.add_field(name = "```👑각인```", value = f"``{Seagami_.ability_engrave[f'ability_engrave{count}']}``", inline = True)
            except:
                components_ = [create_button(label = "바로가기", style = 5, url = f'https://lostark.game.onstove.com/Profile/Character/{캐릭터명}')]
                action_row = create_actionrow(*components_)
                await ctx.reply(embed = embed, components = [action_row])
                try:
                    for count_1 in range(8):
                        del Seagami_.ability_engrave[f'ability_engrave{count_1}']
                except:
                    try:
                        for count_2 in range(12):
                            del Seagami_.ability_battle[f'ability_battle{count_2}']
                        del Seagami_.class_info['class']
                        del Seagami_.Level_['Level']
                        del Seagami_.expedition_Level['expedition']
                        del Seagami_.item_Level['item_Level']
                        del Seagami_.name_['name']
                    except:
                        pass
        else:
            await ctx.reply('``🌷현재 로스트아크가 점검중 인 것 같아요..``')
            try:
                for count_1 in range(8):
                    del Seagami_.ability_engrave[f'ability_engrave{count_1}']
            except:
                try:
                    for count_2 in range(12):
                        del Seagami_.ability_battle[f'ability_battle{count_2}']
                    del Seagami_.class_info['class']
                    del Seagami_.Level_['Level']
                    del Seagami_.expedition_Level['expedition']
                    del Seagami_.item_Level['item_Level']
                    del Seagami_.name_['name']
                except:
                    pass
    else:
        await ctx.reply(content = '``🌷해당 명령어는 이 채널에서 작동하지 않거나, 명령어 채널을 설정해 주셔야 해요.``')
        
@Slash.slash(name="수집품", description="새가미가 캐릭터의 수집품 정보를 검색 해드려요!")
async def search_c(ctx: SlashContext, 캐릭터명):
    await ctx.defer(hidden = False)
    with open('data_channel_c.bin', 'rb') as f:
        channel_c = pickle.load(f)
    if ctx.channel.id in channel_c:
        await Seagami_collection.search_c_info.info_c(ctx, 캐릭터명)
        if Seagami_.code['code'] == '200':
            embed = discord.Embed(color = 0x2F3136)
            embed.add_field(name = f"> ```🌷{캐릭터명}```", value = f"> ``🌷해당 캐릭터의 수집품 검색 결과에요!``", inline = False)
            embed.add_field(name = "```🌷섬의 마음```", value = f"``{Seagami_.heart_counts['heart_'][9:]} / 94개``", inline = True)
            embed.add_field(name = "```🌷오르페우스의 별```", value = f"``{Seagami_.star_counts['count'][12:]} / 7개``", inline = True)
            embed.add_field(name = "```🌷거인의 심장```", value = f"``{Seagami_.heart_1_counts['count'][10:]} / 15개``", inline = True)
            embed.add_field(name = "```🌷위대한 미술품```", value = f"``{Seagami_.art_counts['count'][11:]} / 54개``", inline = True)
            embed.add_field(name = "```🌷모코코 씨앗```", value = f"``{Seagami_.seed_counts['count'][10:]} / 1,238개``", inline = True)
            embed.add_field(name = "```🌷항해 모험물```", value = f"``{Seagami_.adventure_counts['count'][10:]} / 47개``", inline = True)
            embed.add_field(name = "```🌷세계수의 잎```", value = f"``{Seagami_.leaf_counts['count'][10:]} / 61개``", inline = True)
            embed.add_field(name = "```🌷이그네아의 징표```", value = f"``{Seagami_.world_counts['count'][12:]} / 14개``", inline = True)
            embed.add_field(name = "⠀", value = "⠀", inline = True)
            components_c = [create_button(label = "바로가기", style = 5, url = f'https://lostark.game.onstove.com/Profile/Character/{캐릭터명}')]
            action_row = create_actionrow(*components_c)
            await ctx.reply(embed = embed, components = [action_row])
            try:
                del Seagami_.heart_counts['heart_']
                del Seagami_.star_counts['count']
                del Seagami_.heart_1_counts['count']
                del Seagami_.art_counts['count']
                del Seagami_.seed_counts['count']
                del Seagami_.adventure_counts['count']
                del Seagami_.leaf_counts['count']
                del Seagami_.world_counts['count']
            except:
                pass
        else:
            await ctx.reply('``🌷현재 로스트아크가 점검중 인 것 같아요..``')
            try:
                del Seagami_.heart_counts['heart_']
                del Seagami_.star_counts['count']
                del Seagami_.heart_1_counts['count']
                del Seagami_.art_counts['count']
                del Seagami_.seed_counts['count']
                del Seagami_.adventure_counts['count']
                del Seagami_.leaf_counts['count']
                del Seagami_.world_counts['count']
            except:
                pass
    else:
        await ctx.reply(content = '``🌷해당 명령어는 이 채널에서 작동하지 않거나, 명령어 채널을 설정해 주셔야 해요.``')

@Slash.slash(name="도움말", description="새가미의 도움말을 볼 수 있어요!")
async def help_(ctx: SlashContext):
    await ctx.defer(hidden=False)
    number = []
    for guild in Seagami.guilds:
        number.append(guild.name)
    server = len(number)
    embed = discord.Embed(color = 0x2F3136)
    embed.add_field(name = f"> ``🌷새가미 봇 개발자``", value = f"> ``🌷유나#2863``", inline = True)
    embed.add_field(name = "> ``🌷함께 하는 서버``", value = f"> ``🌷{server}개``", inline = True)
    embed.add_field(name = "> ``🌷사용 가능 명령어``", value = "> ``🌷 / 를 입력하세요.``", inline = True)
    embed.add_field(name = "``🌷새가미 봇은 지속적으로 천천히 업데이트 될 예정이에요.``", value = "``🌷버그나 문의 사항은 봇 개발자에게 연락주세요.``", inline = False)
    embed.add_field(name = "``🌷로스트아크 공지사항 알림 설정``", value = "``🌷원하는 채널에서 /도움말 사용 후 아래의 버튼을 눌러서 설정할 수 있어요.``", inline = False)
    components_new = [create_button(label = "알림 채널설정", style = 1, custom_id = 'cat_', disabled = False), create_button(label = "알림 채널변경", style = 4, custom_id = 'cat_del')]
    action_row = create_actionrow(*components_new)
    await ctx.reply(embed = embed, components = [action_row])

@Slash.component_callback()
async def cat_(ctx: ComponentContext):
    await ctx.defer(hidden=False)
    Seagami_.text_channel.clear()
    with open('data_channel.bin', 'rb') as f:
        Seagami_.text_channel = pickle.load(f)
    if ctx.channel.id not in Seagami_.text_channel:
        Seagami_.text_channel.append(ctx.channel.id)
        try:
            with open('data_channel.bin', 'rb') as f:
                text_channels = pickle.load(f)
            if ctx.channel.id not in text_channels:
                with open('data_channel.bin', 'a') as f:
                    pickle.dump(ctx.channel.id, f)
                await ctx.reply(content = "``🌷알림 채널설정이 완료되었어요!``")
            else:
                await ctx.reply(content = '``🌷이미 알림 채널로 설정되어있어요!``')
        except:
            with open('data_channel.bin', 'wb') as f:
                pickle.dump(Seagami_.text_channel, f)
            await ctx.reply(content = "``🌷알림 채널설정이 완료되었어요!``")
    else:
        await ctx.reply(content = '``🌷이미 알림 채널로 설정되어있어요!``')

@Slash.component_callback()
async def cat_del(ctx: ComponentContext):
    await ctx.defer(hidden=False)
    Seagami_.text_channel.clear()
    try:
        with open('data_channel.bin', 'rb') as f:
            Seagami_.text_channel = pickle.load(f)
        Seagami_.text_channel.remove(ctx.channel.id)
        with open('data_channel.bin', 'wb') as f:
            pickle.dump(Seagami_.text_channel, f)
        await ctx.reply(content = "``🌷알림 채널에서 제외되었어요!``")
    except:
        await ctx.reply(content = "``🌷알림 채널로 설정되어 있지 않아요!``")  
  
@Slash.slash(name="군단장", description="새가미가 군단장 컨텐츠의 보상을 검색 해드려요! (예시 : 발탄 노말)")
async def content_(ctx: SlashContext, 군단장):
    await ctx.defer(hidden = False)
    with open('data_channel_c.bin', 'rb') as f:
        channel_c = pickle.load(f)
    if ctx.channel.id in channel_c:
        if 군단장 == '발탄 노말':
            embed_1 = discord.Embed(color = 0x2F3136)
            embed_1.add_field(name = f"``🌷발탄 노말 1관문``", value = f"``클리어 골드 : 800골드`` \n ``기본 보상 : 마수의 뼈 1개, 마수의 힘줄 2개`` \n ``더보기 보상 : 마수의 뼈 1개, 마수의 힘줄 2개``", inline = False)
            embed_1.add_field(name = f"``🌷발탄 노말 2관문``", value = f"``클리어 골드 : 2500골드`` \n ``기본 보상 : 마수의 뼈 2개, 마수의 힘줄 3개`` \n ``더보기 보상 : 마수의 뼈 1개, 마수의 힘줄 3개``", inline = False)
            await ctx.reply(embed = embed_1)
        elif 군단장 == '발탄 하드':
            embed_2 = discord.Embed(color = 0x2F3136)
            embed_2.add_field(name = f"``🌷발탄 하드 1관문``", value = f"``클리어 골드 : 1000골드`` \n ``기본 보상 : 마수의 뼈 2개`` \n ``더보기 보상 : 마수의 뼈 2개``", inline = False)
            embed_2.add_field(name = f"``🌷발탄 하드 2관문``", value = f"``클리어 골드 : 3500골드`` \n ``기본 보상 : 마수의 뼈 3개`` \n ``더보기 보상 : 마수의 뼈 3개``", inline = False)
            await ctx.reply(embed = embed_2)
        elif 군단장 == '비아키스 노말' or 군단장 == '비아 노말':
            embed_3 = discord.Embed(color = 0x2F3136)
            embed_3.add_field(name = f"``💕비아키스 노말 1관문``", value = f"``클리어 골드 : 500골드`` \n ``기본 보상 : 욕망의 송곳니 1개`` \n ``더보기 보상 : 욕망의 송곳니 1개``", inline = False)
            embed_3.add_field(name = f"``💕비아키스 노말 2관문``", value = f"``클리어 골드 : 600골드`` \n ``기본 보상 : 욕망의 날개 1개, 욕망의 송곳니 1개`` \n ``더보기 보상 : 욕망의 날개 1개, 욕망의 송곳니 1개``", inline = False)
            embed_3.add_field(name = f"``💕비아키스 노말 3관문``", value = f"``클리어 골드 : 2200골드`` \n ``기본 보상 : 욕망의 날개 2개, 욕망의 송곳니 3개`` \n ``더보기 보상 : 욕망의 날개 1개, 욕망의 송곳니 3개``", inline = False)
            await ctx.reply(embed = embed_3)
        elif 군단장 == '비아키스 하드' or 군단장 == '비아 하드':
            embed_4 = discord.Embed(color = 0x2F3136)
            embed_4.add_field(name = f"``💕비아키스 하드 1관문``", value = f"``클리어 골드 : 500골드`` \n ``기본 보상 : 욕망의 날개 1개`` \n ``더보기 보상 : 욕망의 날개 1개``", inline = False)
            embed_4.add_field(name = f"``💕비아키스 하드 2관문``", value = f"``클리어 골드 : 1000골드`` \n ``기본 보상 : 욕망의 날개 2개`` \n ``더보기 보상 : 욕망의 날개 2개``", inline = False)
            embed_4.add_field(name = f"``💕비아키스 하드 3관문``", value = f"``클리어 골드 : 3000골드`` \n ``기본 보상 : 욕망의 날개 2개`` \n ``더보기 보상 : 욕망의 날개 2개``", inline = False)
            await ctx.reply(embed = embed_4)
        elif 군단장 == '쿠크 노말' or 군단장 == '쿠크세이튼 노말' or 군단장 == '쿠쿠 노말' or 군단장 == '쿠쿠세이튼 노말':
            embed_5 = discord.Embed(color = 0x2F3136)
            embed_5.add_field(name = f"``🎺쿠크세이튼 노말 1관문``", value = f"``클리어 골드 : 500골드`` \n ``기본 보상 : 광기의 나팔 1개`` \n ``더보기 보상 : 광기의 나팔 1개``", inline = False)
            embed_5.add_field(name = f"``🎺쿠크세이튼 노말 2관문``", value = f"``클리어 골드 : 1000골드`` \n ``기본 보상 : 광기의 나팔 2개`` \n ``더보기 보상 : 광기의 나팔 2개``", inline = False)
            embed_5.add_field(name = f"``🎺쿠크세이튼 노말 3관문``", value = f"``클리어 골드 : 3000골드`` \n ``기본 보상 : 광기의 나팔 2개, 에스더의 기운`` \n ``더보기 보상 : 광기의 나팔 2개``", inline = False)
            await ctx.reply(embed = embed_5)
        elif 군단장 == '아브렐슈드 노말' or 군단장 == '아브 노말':
            embed_6 = discord.Embed(color = 0x2F3136)
            embed_6.add_field(name = f"``🔯아브렐슈드 노말 1~2관문``", value = f"``클리어 골드 : 4500골드`` \n ``기본 보상 : 몽환의 뿔 7개`` \n ``더보기 보상 : 몽환의 뿔 7개``", inline = False)
            embed_6.add_field(name = f"``🔯아브렐슈드 노말 3~4관문``", value = f"``클리어 골드 : 1500골드`` \n ``기본 보상 : 몽환의 뿔 7개`` \n ``더보기 보상 : 몽환의 뿔 7개``", inline = False)
            embed_6.add_field(name = f"``🔯아브렐슈드 노말 5~6관문``", value = f"``클리어 골드 : 1500골드`` \n ``기본 보상 : 몽환의 뿔 8개, 에스더의 기운`` \n ``더보기 보상 : 몽환의 뿔 8개``", inline = False)
            await ctx.reply(embed = embed_6)
        elif 군단장 == '아브렐슈드 하드' or 군단장 == '아브 하드':
            embed_7 = discord.Embed(color = 0x2F3136)
            embed_7.add_field(name = f"``🔯아브렐슈드 하드 1~2관문``", value = f"``정확한 보상 목록이 뜨면 업데이트 될 예정입니다.``", inline = False)
            embed_7.add_field(name = f"``🔯아브렐슈드 하드 3~4관문``", value = f"``정확한 보상 목록이 뜨면 업데이트 될 예정입니다.``", inline = False)
            embed_7.add_field(name = f"``🔯아브렐슈드 하드 5~6관문``", value = f"``정확한 보상 목록이 뜨면 업데이트 될 예정입니다.``", inline = False)
            await ctx.reply(embed = embed_7)
    else:
        await ctx.reply(content = '``🌷해당 명령어는 이 채널에서 작동하지 않거나, 명령어 채널을 설정해 주셔야 해요.``')

@Slash.slash(name="명령어", description="새가미 봇이 명령어를 사용할 수 있는 채널을 지정할 수 있어요!")
async def help_(ctx: SlashContext):
    await ctx.defer(hidden=False)
    number = []
    for guild in Seagami.guilds:
        number.append(guild.name)
    server = len(number)
    embed = discord.Embed(color = 0x2F3136)
    embed.add_field(name = f"> ``🌷새가미 봇 개발자``", value = "> ``🌷유나#2863``", inline = True)
    embed.add_field(name = "> ``🌷함께 하는 서버``", value = f"> ``🌷{server}개``", inline = True)
    embed.add_field(name = "> ``🌷사용 가능 명령어``", value = "> ``🌷 / 를 입력하세요.``", inline = True)
    embed.add_field(name = "``🌷새가미 봇은 지속적으로 천천히 업데이트 될 예정이에요.``", value = "``🌷버그나 문의 사항은 봇 개발자에게 연락주세요.``", inline = False)
    embed.add_field(name = "``🌷명령어 채널 설정``", value = "``🌷원하는 채널에서 /명령어 사용 후 아래의 버튼을 눌러서 설정할 수 있어요.``", inline = False)
    components_new = [create_button(label = "명령어 채널설정", style = 1, custom_id = 'cat_c', disabled = False), create_button(label = "명령어 채널변경", style = 4, custom_id = 'cat_c_del')]
    action_row = create_actionrow(*components_new)
    await ctx.reply(embed = embed, components = [action_row])

@Slash.component_callback()
async def cat_c(ctx: ComponentContext):
    await ctx.defer(hidden=False)
    Seagami_.text_channel_c.clear()
    with open('data_channel_c.bin', 'rb') as f:
        Seagami_.text_channel_c = pickle.load(f)
    if ctx.channel.id not in Seagami_.text_channel_c:
        Seagami_.text_channel_c.append(ctx.channel.id)
        try:
            with open('data_channel_c.bin', 'rb') as f:
                text_channels_ = pickle.load(f)
            if ctx.channel.id not in text_channels_:
                with open('data_channel_c.bin', 'a') as f:
                    pickle.dump(ctx.channel.id, f)
                await ctx.reply(content = "``🌷명령어 채널설정이 완료되었어요!``")
            else:
                await ctx.reply(content = '``🌷이미 명령어 채널로 설정되어있어요!``')
        except:
            with open('data_channel_c.bin', 'wb') as f:
                pickle.dump(Seagami_.text_channel_c, f)
            await ctx.reply(content = "``🌷명령어 채널설정이 완료되었어요!``")
    else:
        await ctx.reply(content = '``🌷이미 명령어 채널로 설정되어있어요!``')

@Slash.component_callback()
async def cat_c_del(ctx: ComponentContext):
    await ctx.defer(hidden=False)
    Seagami_.text_channel_c.clear()
    try:
        with open('data_channel_c.bin', 'rb') as f:
            Seagami_.text_channel_c = pickle.load(f)
        Seagami_.text_channel_c.remove(ctx.channel.id)
        with open('data_channel_c.bin', 'wb') as f:
            pickle.dump(Seagami_.text_channel_c, f)
        await ctx.reply(content = "``🌷명령어 채널에서 제외되었어요!``")
    except:
        await ctx.reply(content = "``🌷명령어 채널로 설정되어 있지 않아요!``")            

@Slash.slash(name="등록", description="캐릭터를 등록하여 컨텐츠를 관리 할 수 있어요!")
async def help_(ctx: SlashContext, 캐릭터명):
    await ctx.defer(hidden=True)     
    try:  
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_ = pickle.load(f)
        await ctx.reply(content = f"``🌷이미 등록된 유저에요..! 우선 1개의 캐릭터만 지원해요..``")
    except:
        user = {
        'id':'{}'.format(ctx.author.id),
        'name':'{}'.format(캐릭터명),
        '_일일 에포나':'0/3',
        '_가디언 영혼':'0/2',
        '_카오스 던전':'0/2',
        '_발탄':'관문 진행도가 없습니다.',
        '_비아키스':'관문 진행도가 없습니다.',
        '_쿠크세이튼':'관문 진행도가 없습니다.',
        '_아브렐슈드':'관문 진행도가 없습니다.',
        '_아르고스':'관문 진행도가 없습니다.',
        '_도전 어비스':'0/2',
        '_도전 레이드':'0/3'
        }  
        if os.path.isdir(f'user/'):
            with open(f'user/{ctx.author.id}_data.bin', 'wb') as f:
                pickle.dump(user, f)
        else:
            os.mkdir(f'user/')
            with open(f'user/{ctx.author.id}_data.bin', 'wb') as f:
                pickle.dump(user, f)
        await ctx.reply(content = '``🌷등록이 완료되었어요..! 우선 1개의 캐릭터만 지원해요..``')

@Slash.slash(name="삭제", description="등록한 캐릭터를 삭제할 수 있어요!")
async def cat_id_del(ctx: ComponentContext):
    await ctx.defer(hidden=True)
    if os.path.isfile(f'user/{ctx.author.id}_data.bin'):
        os.remove(f'user/{ctx.author.id}_data.bin')
        await ctx.reply(content = '``🌷등록된 캐릭터 삭제가 완료되었어요..!``')
    else:
        await ctx.reply(content = '``🌷캐릭터가 등록되어 있지 않아요..!``')

@Slash.slash(name="도우미", description="어떤 컨텐츠를 완료하였는지 체크하고, 확인할 수 있어요!")
async def cat_note(ctx: ComponentContext):
    await ctx.defer(hidden=True)
    try:
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check = pickle.load(f)
        embed = discord.Embed(color = 0x2F3136)
        embed.add_field(name = "> ``🌷숙제 도우미``", value = f"> ``🌷{user_check['name']}``", inline = False)
        embed.add_field(name = "``🌷일일 에포나``", value = f"``{user_check['_일일 에포나']}``", inline = True)
        embed.add_field(name = "``🌷가디언 영혼``", value = f"``{user_check['_가디언 영혼']}``", inline = True)
        embed.add_field(name = "``🌷카오스 던전``", value = f"``{user_check['_카오스 던전']}``", inline = True)
        embed.add_field(name = "``🌷발탄``", value = f"``{user_check['_발탄']}``", inline = True)
        embed.add_field(name = "``🌷비아키스``", value = f"``{user_check['_비아키스']}``", inline = True)
        embed.add_field(name = "``🌷쿠크세이튼``", value = f"``{user_check['_쿠크세이튼']}``", inline = True)
        embed.add_field(name = "``🌷아브렐슈드``", value = f"``{user_check['_아브렐슈드']}``", inline = True)
        embed.add_field(name = "``🌷아르고스``", value = f"``{user_check['_아르고스']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        embed.add_field(name = "``🌷도전 어비스 던전``", value = f"``{user_check['_도전 어비스']}``", inline = True)
        embed.add_field(name = "``🌷도전 레이드``", value = f"``{user_check['_도전 레이드']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        components_new = [
        create_button(label = "일일", style = 3, custom_id = 'check_1'), 
        create_button(label = "주간", style = 1, custom_id = 'check_2'),
        create_button(label = "초기화", style = 4, custom_id = 'check_del')
        ]
        action_row = create_actionrow(*components_new)
        await ctx.reply(embed = embed, components = [action_row])
    except:
        await ctx.reply(content = '``🌷먼저 캐릭터 등록을 해주세요..!``')    

@Slash.component_callback()
async def check_1(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    if os.path.isfile(f'user/{ctx.author.id}_data.bin'):
        select = create_select(
        options=[
            create_select_option("일일 에포나", description = '일일 에포나를 완료하였어요.', value="check_1_1"),
            create_select_option("가디언 영혼", description = '가디언 영혼 수확을 완료하였어요.', value="check_1_2"),
            create_select_option("카오스 던전", description = '카오스 던전을 완료하였어요.', value="check_1_3")
        ],
        custom_id = 'check_111_1'
        )
        action_row = create_actionrow(select)
        await ctx.edit_origin(components = [action_row])
    else:
        await ctx.reply(content = '``🌷먼저 캐릭터 등록을 해주세요..!``')    

@Slash.component_callback()
async def check_111_1(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    try:
        if ctx.selected_options == ['check_1_1']:
            with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
                user_check_ = pickle.load(f)
            user_check_['_일일 에포나'] = '3/3'
            with open(f'user/{ctx.author.id}_data.bin', 'wb') as f:
                pickle.dump(user_check_, f)
            with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
                user_check = pickle.load(f)
            embed = discord.Embed(color = 0x2F3136)
            embed.add_field(name = "> ``🌷숙제 도우미``", value = f"> ``🌷{user_check['name']}``", inline = False)
            embed.add_field(name = "``🌷일일 에포나``", value = f"``{user_check['_일일 에포나']}``", inline = True)
            embed.add_field(name = "``🌷가디언 영혼``", value = f"``{user_check['_가디언 영혼']}``", inline = True)
            embed.add_field(name = "``🌷카오스 던전``", value = f"``{user_check['_카오스 던전']}``", inline = True)
            embed.add_field(name = "``🌷발탄``", value = f"``{user_check['_발탄']}``", inline = True)
            embed.add_field(name = "``🌷비아키스``", value = f"``{user_check['_비아키스']}``", inline = True)
            embed.add_field(name = "``🌷쿠크세이튼``", value = f"``{user_check['_쿠크세이튼']}``", inline = True)
            embed.add_field(name = "``🌷아브렐슈드``", value = f"``{user_check['_아브렐슈드']}``", inline = True)
            embed.add_field(name = "``🌷아르고스``", value = f"``{user_check['_아르고스']}``", inline = True)
            embed.add_field(name = "⠀", value = "⠀", inline = True)
            embed.add_field(name = "``🌷도전 어비스 던전``", value = f"``{user_check['_도전 어비스']}``", inline = True)
            embed.add_field(name = "``🌷도전 레이드``", value = f"``{user_check['_도전 레이드']}``", inline = True)
            embed.add_field(name = "⠀", value = "⠀", inline = True)
            components_new = [
                create_button(label = "일일", style = 3, custom_id = 'check_1'), 
                create_button(label = "주간", style = 1, custom_id = 'check_2'),
                create_button(label = "초기화", style = 4, custom_id = 'check_del')
            ]
            action_row = create_actionrow(*components_new)
            await ctx.edit_origin(embed = embed, components = [action_row])
        elif ctx.selected_options == ['check_1_2']:
            with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
                user_check_ = pickle.load(f)
            user_check_['_가디언 영혼'] = '2/2'
            with open(f'user/{ctx.author.id}_data.bin', 'wb') as f:
                pickle.dump(user_check_, f)
            with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
                user_check = pickle.load(f)
            embed = discord.Embed(color = 0x2F3136)
            embed.add_field(name = "> ``🌷숙제 도우미``", value = f"> ``🌷{user_check['name']}``", inline = False)
            embed.add_field(name = "``🌷일일 에포나``", value = f"``{user_check['_일일 에포나']}``", inline = True)
            embed.add_field(name = "``🌷가디언 영혼``", value = f"``{user_check['_가디언 영혼']}``", inline = True)
            embed.add_field(name = "``🌷카오스 던전``", value = f"``{user_check['_카오스 던전']}``", inline = True)
            embed.add_field(name = "``🌷발탄``", value = f"``{user_check['_발탄']}``", inline = True)
            embed.add_field(name = "``🌷비아키스``", value = f"``{user_check['_비아키스']}``", inline = True)
            embed.add_field(name = "``🌷쿠크세이튼``", value = f"``{user_check['_쿠크세이튼']}``", inline = True)
            embed.add_field(name = "``🌷아브렐슈드``", value = f"``{user_check['_아브렐슈드']}``", inline = True)
            embed.add_field(name = "``🌷아르고스``", value = f"``{user_check['_아르고스']}``", inline = True)
            embed.add_field(name = "⠀", value = "⠀", inline = True)
            embed.add_field(name = "``🌷도전 어비스 던전``", value = f"``{user_check['_도전 어비스']}``", inline = True)
            embed.add_field(name = "``🌷도전 레이드``", value = f"``{user_check['_도전 레이드']}``", inline = True)
            embed.add_field(name = "⠀", value = "⠀", inline = True)
            components_new = [
                create_button(label = "일일", style = 3, custom_id = 'check_1'), 
                create_button(label = "주간", style = 1, custom_id = 'check_2'),
                create_button(label = "초기화", style = 4, custom_id = 'check_del')
            ]
            action_row = create_actionrow(*components_new)
            await ctx.edit_origin(embed = embed, components = [action_row])
        elif ctx.selected_options == ['check_1_3']:
            with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
                user_check_ = pickle.load(f)
            user_check_['_카오스 던전'] = '2/2'
            with open(f'user/{ctx.author.id}_data.bin', 'wb') as f:
                pickle.dump(user_check_, f)
            with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
                user_check = pickle.load(f)
            embed = discord.Embed(color = 0x2F3136)
            embed.add_field(name = "> ``🌷숙제 도우미``", value = f"> ``🌷{user_check['name']}``", inline = False)
            embed.add_field(name = "``🌷일일 에포나``", value = f"``{user_check['_일일 에포나']}``", inline = True)
            embed.add_field(name = "``🌷가디언 영혼``", value = f"``{user_check['_가디언 영혼']}``", inline = True)
            embed.add_field(name = "``🌷카오스 던전``", value = f"``{user_check['_카오스 던전']}``", inline = True)
            embed.add_field(name = "``🌷발탄``", value = f"``{user_check['_발탄']}``", inline = True)
            embed.add_field(name = "``🌷비아키스``", value = f"``{user_check['_비아키스']}``", inline = True)
            embed.add_field(name = "``🌷쿠크세이튼``", value = f"``{user_check['_쿠크세이튼']}``", inline = True)
            embed.add_field(name = "``🌷아브렐슈드``", value = f"``{user_check['_아브렐슈드']}``", inline = True)
            embed.add_field(name = "``🌷아르고스``", value = f"``{user_check['_아르고스']}``", inline = True)
            embed.add_field(name = "⠀", value = "⠀", inline = True)
            embed.add_field(name = "``🌷도전 어비스 던전``", value = f"``{user_check['_도전 어비스']}``", inline = True)
            embed.add_field(name = "``🌷도전 레이드``", value = f"``{user_check['_도전 레이드']}``", inline = True)
            embed.add_field(name = "⠀", value = "⠀", inline = True)
            components_new = [
                create_button(label = "일일", style = 3, custom_id = 'check_1'), 
                create_button(label = "주간", style = 1, custom_id = 'check_2'),
                create_button(label = "초기화", style = 4, custom_id = 'check_del')
            ]
            action_row = create_actionrow(*components_new)
            await ctx.edit_origin(embed = embed, components = [action_row])
    except:
        await ctx.reply(content = '``🌷먼저 캐릭터 등록을 해주세요..!``') 

@Slash.component_callback()
async def check_2(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    if os.path.isfile(f'user/{ctx.author.id}_data.bin'):
        select = create_select(
        options=[
            create_select_option("군단장 레이드", description = '군단장 레이드를 완료하였어요.', value="check_2_1"),
            create_select_option("어비스 레이드", description = '어비스 레이드를 완료하였어요.', value="check_2_2"),
            create_select_option("도전 레이드 / 어비스 던전", description = '도전 레이드 / 어비스던전을 완료하였어요.', value="check_2_3")
        ],
        custom_id = 'check_222_1'
        )
        action_row = create_actionrow(select)
        await ctx.edit_origin(components = [action_row])
    else:
        await ctx.reply(content = '``🌷먼저 캐릭터 등록을 해주세요..!``')  

@Slash.component_callback()
async def check_222_1(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    if ctx.selected_options == ['check_2_1']:
        select = create_select(
        options=[
        create_select_option("마수군단장 : 발탄", description = '마수군단장 : 발탄을 완료하였어요.', value="1"),
        create_select_option("욕망군단장 : 비아키스", description = '욕망군단장 : 비아키스를 완료하였어요.', value="2"),
        create_select_option("광기군단장 : 쿠크세이튼", description = '광기군단장 : 쿠크세이튼을 완료하였어요.', value="3"),
        create_select_option("몽환군단장 : 아브렐슈드", description = '몽환군단장 : 아브렐슈드를 완료하였어요.', value="4")
        ],
        custom_id = 'check_222_2'
        )
        action_row = create_actionrow(select)
        await ctx.edit_origin(components = [action_row])
    elif ctx.selected_options == ['check_2_2']:
        select = create_select(
        options=[
        create_select_option("어비스 레이드 : 아르고스", description = '어비스 레이드 : 아르고스를 완료하였어요.', value="5"),
        ],
        custom_id = 'check_222_3'
        )
        action_row = create_actionrow(select)
        await ctx.edit_origin(components = [action_row])
    elif ctx.selected_options == ['check_2_3']:
        select = create_select(
        options=[
        create_select_option("도전 레이드", description = '이번 주 도전 레이드를 완료하였어요.', value="5"),
        create_select_option("도전 어비스 던전", description = '이번 주 도전 어비스 던전을 완료하였어요.', value="2")
        ],
        custom_id = 'check_222_3'
        )
        action_row = create_actionrow(select)
        await ctx.edit_origin(components = [action_row])

@Slash.component_callback()
async def check_222_3(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    components_new = [
        create_button(label = "1페이즈", style = 1, custom_id = 'check_2222_1'), 
        create_button(label = "2페이즈", style = 1, custom_id = 'check_2222_2'),
        create_button(label = "3페이즈", style = 1, custom_id = 'check_2222_3')
        ]
    action_row = create_actionrow(*components_new)
    await ctx.edit_origin(components = [action_row])

@Slash.component_callback()
async def check_2222_1(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    try:
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check_ = pickle.load(f)
        user_check_['_아르고스'] = '1페이즈 클리어'
        with open(f'user/{ctx.author.id}_data.bin', 'wb') as f:
            pickle.dump(user_check_, f)
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check = pickle.load(f)
        embed = discord.Embed(color = 0x2F3136)
        embed.add_field(name = "> ``🌷숙제 도우미``", value = f"> ``🌷{user_check['name']}``", inline = False)
        embed.add_field(name = "``🌷일일 에포나``", value = f"``{user_check['_일일 에포나']}``", inline = True)
        embed.add_field(name = "``🌷가디언 영혼``", value = f"``{user_check['_가디언 영혼']}``", inline = True)
        embed.add_field(name = "``🌷카오스 던전``", value = f"``{user_check['_카오스 던전']}``", inline = True)
        embed.add_field(name = "``🌷발탄``", value = f"``{user_check['_발탄']}``", inline = True)
        embed.add_field(name = "``🌷비아키스``", value = f"``{user_check['_비아키스']}``", inline = True)
        embed.add_field(name = "``🌷쿠크세이튼``", value = f"``{user_check['_쿠크세이튼']}``", inline = True)
        embed.add_field(name = "``🌷아브렐슈드``", value = f"``{user_check['_아브렐슈드']}``", inline = True)
        embed.add_field(name = "``🌷아르고스``", value = f"``{user_check['_아르고스']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        embed.add_field(name = "``🌷도전 어비스 던전``", value = f"``{user_check['_도전 어비스']}``", inline = True)
        embed.add_field(name = "``🌷도전 레이드``", value = f"``{user_check['_도전 레이드']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        components_new = [
            create_button(label = "일일", style = 3, custom_id = 'check_1'), 
            create_button(label = "주간", style = 1, custom_id = 'check_2'),
            create_button(label = "초기화", style = 4, custom_id = 'check_del')
        ]
        action_row = create_actionrow(*components_new)
        await ctx.edit_origin(embed = embed, components = [action_row])
    except:
        await ctx.reply(content = '``🌷먼저 캐릭터 등록을 해주세요..!``') 

@Slash.component_callback()
async def check_2222_2(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    try:
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check_ = pickle.load(f)
        user_check_['_아르고스'] = '2페이즈 클리어'
        with open(f'user/{ctx.author.id}_data.bin', 'wb') as f:
            pickle.dump(user_check_, f)
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check = pickle.load(f)
        embed = discord.Embed(color = 0x2F3136)
        embed.add_field(name = "> ``🌷숙제 도우미``", value = f"> ``🌷{user_check['name']}``", inline = False)
        embed.add_field(name = "``🌷일일 에포나``", value = f"``{user_check['_일일 에포나']}``", inline = True)
        embed.add_field(name = "``🌷가디언 영혼``", value = f"``{user_check['_가디언 영혼']}``", inline = True)
        embed.add_field(name = "``🌷카오스 던전``", value = f"``{user_check['_카오스 던전']}``", inline = True)
        embed.add_field(name = "``🌷발탄``", value = f"``{user_check['_발탄']}``", inline = True)
        embed.add_field(name = "``🌷비아키스``", value = f"``{user_check['_비아키스']}``", inline = True)
        embed.add_field(name = "``🌷쿠크세이튼``", value = f"``{user_check['_쿠크세이튼']}``", inline = True)
        embed.add_field(name = "``🌷아브렐슈드``", value = f"``{user_check['_아브렐슈드']}``", inline = True)
        embed.add_field(name = "``🌷아르고스``", value = f"``{user_check['_아르고스']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        embed.add_field(name = "``🌷도전 어비스 던전``", value = f"``{user_check['_도전 어비스']}``", inline = True)
        embed.add_field(name = "``🌷도전 레이드``", value = f"``{user_check['_도전 레이드']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        components_new = [
            create_button(label = "일일", style = 3, custom_id = 'check_1'), 
            create_button(label = "주간", style = 1, custom_id = 'check_2'),
            create_button(label = "초기화", style = 4, custom_id = 'check_del')
        ]
        action_row = create_actionrow(*components_new)
        await ctx.edit_origin(embed = embed, components = [action_row])
    except:
        await ctx.reply(content = '``🌷먼저 캐릭터 등록을 해주세요..!``')

@Slash.component_callback()
async def check_2222_3(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    try:
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check_ = pickle.load(f)
        user_check_['_아르고스'] = '3페이즈 클리어'
        with open(f'user/{ctx.author.id}_data.bin', 'wb') as f:
            pickle.dump(user_check_, f)
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check = pickle.load(f)
        embed = discord.Embed(color = 0x2F3136)
        embed.add_field(name = "> ``🌷숙제 도우미``", value = f"> ``🌷{user_check['name']}``", inline = False)
        embed.add_field(name = "``🌷일일 에포나``", value = f"``{user_check['_일일 에포나']}``", inline = True)
        embed.add_field(name = "``🌷가디언 영혼``", value = f"``{user_check['_가디언 영혼']}``", inline = True)
        embed.add_field(name = "``🌷카오스 던전``", value = f"``{user_check['_카오스 던전']}``", inline = True)
        embed.add_field(name = "``🌷발탄``", value = f"``{user_check['_발탄']}``", inline = True)
        embed.add_field(name = "``🌷비아키스``", value = f"``{user_check['_비아키스']}``", inline = True)
        embed.add_field(name = "``🌷쿠크세이튼``", value = f"``{user_check['_쿠크세이튼']}``", inline = True)
        embed.add_field(name = "``🌷아브렐슈드``", value = f"``{user_check['_아브렐슈드']}``", inline = True)
        embed.add_field(name = "``🌷아르고스``", value = f"``{user_check['_아르고스']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        embed.add_field(name = "``🌷도전 어비스 던전``", value = f"``{user_check['_도전 어비스']}``", inline = True)
        embed.add_field(name = "``🌷도전 레이드``", value = f"``{user_check['_도전 레이드']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        components_new = [
            create_button(label = "일일", style = 3, custom_id = 'check_1'), 
            create_button(label = "주간", style = 1, custom_id = 'check_2'),
            create_button(label = "초기화", style = 4, custom_id = 'check_del')
        ]
        action_row = create_actionrow(*components_new)
        await ctx.edit_origin(embed = embed, components = [action_row])
    except:
        await ctx.reply(content = '``🌷먼저 캐릭터 등록을 해주세요..!``')                

@Slash.component_callback()
async def check_222_2(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    if ctx.selected_options == ['1']:
        components_new = [
        create_button(label = "1관문", style = 1, custom_id = 'check_2_1_1'), 
        create_button(label = "2관문", style = 1, custom_id = 'check_2_1_2')
        ]
        action_row = create_actionrow(*components_new)
        await ctx.edit_origin(components = [action_row])
    if ctx.selected_options == ['2']:
        components_new = [
        create_button(label = "1관문", style = 1, custom_id = 'check_2_2_1'), 
        create_button(label = "2관문", style = 1, custom_id = 'check_2_2_2'),
        create_button(label = "3관문", style = 1, custom_id = 'check_2_2_3')
        ]
        action_row = create_actionrow(*components_new)
        await ctx.edit_origin(components = [action_row])
    if ctx.selected_options == ['3']:
        components_new = [
        create_button(label = "1관문", style = 1, custom_id = 'check_2_3_1'), 
        create_button(label = "2관문", style = 1, custom_id = 'check_2_3_2'),
        create_button(label = "3관문", style = 1, custom_id = 'check_2_3_3')
        ]
        action_row = create_actionrow(*components_new)
        await ctx.edit_origin(components = [action_row])
    if ctx.selected_options == ['4']:
        components_new = [
        create_button(label = "1~2관문", style = 1, custom_id = 'check_2_4_1'), 
        create_button(label = "3~4관문", style = 1, custom_id = 'check_2_4_2'),
        create_button(label = "5~6관문", style = 1, custom_id = 'check_2_4_3')
        ]
        action_row = create_actionrow(*components_new)
        await ctx.edit_origin(components = [action_row])

@Slash.component_callback()
async def check_2_1_1(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    try:
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check_ = pickle.load(f)
        user_check_['_발탄'] = '1관문 클리어'
        with open(f'user/{ctx.author.id}_data.bin', 'wb') as f:
            pickle.dump(user_check_, f)
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check = pickle.load(f)
        embed = discord.Embed(color = 0x2F3136)
        embed.add_field(name = "> ``🌷숙제 도우미``", value = f"> ``🌷{user_check['name']}``", inline = False)
        embed.add_field(name = "``🌷일일 에포나``", value = f"``{user_check['_일일 에포나']}``", inline = True)
        embed.add_field(name = "``🌷가디언 영혼``", value = f"``{user_check['_가디언 영혼']}``", inline = True)
        embed.add_field(name = "``🌷카오스 던전``", value = f"``{user_check['_카오스 던전']}``", inline = True)
        embed.add_field(name = "``🌷발탄``", value = f"``{user_check['_발탄']}``", inline = True)
        embed.add_field(name = "``🌷비아키스``", value = f"``{user_check['_비아키스']}``", inline = True)
        embed.add_field(name = "``🌷쿠크세이튼``", value = f"``{user_check['_쿠크세이튼']}``", inline = True)
        embed.add_field(name = "``🌷아브렐슈드``", value = f"``{user_check['_아브렐슈드']}``", inline = True)
        embed.add_field(name = "``🌷아르고스``", value = f"``{user_check['_아르고스']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        embed.add_field(name = "``🌷도전 어비스 던전``", value = f"``{user_check['_도전 어비스']}``", inline = True)
        embed.add_field(name = "``🌷도전 레이드``", value = f"``{user_check['_도전 레이드']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        components_new = [
            create_button(label = "일일", style = 3, custom_id = 'check_1'), 
            create_button(label = "주간", style = 1, custom_id = 'check_2'),
            create_button(label = "초기화", style = 4, custom_id = 'check_del')
        ]
        action_row = create_actionrow(*components_new)
        await ctx.edit_origin(embed = embed, components = [action_row])
    except:
        await ctx.reply(content = '``🌷먼저 캐릭터 등록을 해주세요..!``') 

@Slash.component_callback()
async def check_2_1_2(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    try:
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check_ = pickle.load(f)
        user_check_['_발탄'] = '2관문 클리어'
        with open(f'user/{ctx.author.id}_data.bin', 'wb') as f:
            pickle.dump(user_check_, f)
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check = pickle.load(f)
        embed = discord.Embed(color = 0x2F3136)
        embed.add_field(name = "> ``🌷숙제 도우미``", value = f"> ``🌷{user_check['name']}``", inline = False)
        embed.add_field(name = "``🌷일일 에포나``", value = f"``{user_check['_일일 에포나']}``", inline = True)
        embed.add_field(name = "``🌷가디언 영혼``", value = f"``{user_check['_가디언 영혼']}``", inline = True)
        embed.add_field(name = "``🌷카오스 던전``", value = f"``{user_check['_카오스 던전']}``", inline = True)
        embed.add_field(name = "``🌷발탄``", value = f"``{user_check['_발탄']}``", inline = True)
        embed.add_field(name = "``🌷비아키스``", value = f"``{user_check['_비아키스']}``", inline = True)
        embed.add_field(name = "``🌷쿠크세이튼``", value = f"``{user_check['_쿠크세이튼']}``", inline = True)
        embed.add_field(name = "``🌷아브렐슈드``", value = f"``{user_check['_아브렐슈드']}``", inline = True)
        embed.add_field(name = "``🌷아르고스``", value = f"``{user_check['_아르고스']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        embed.add_field(name = "``🌷도전 어비스 던전``", value = f"``{user_check['_도전 어비스']}``", inline = True)
        embed.add_field(name = "``🌷도전 레이드``", value = f"``{user_check['_도전 레이드']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        components_new = [
            create_button(label = "일일", style = 3, custom_id = 'check_1'), 
            create_button(label = "주간", style = 1, custom_id = 'check_2'),
            create_button(label = "초기화", style = 4, custom_id = 'check_del')
        ]
        action_row = create_actionrow(*components_new)
        await ctx.edit_origin(embed = embed, components = [action_row])
    except:
        await ctx.reply(content = '``🌷먼저 캐릭터 등록을 해주세요..!``') 

@Slash.component_callback()
async def check_2_2_1(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    try:
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check_ = pickle.load(f)
        user_check_['_비아키스'] = '1관문 클리어'
        with open(f'user/{ctx.author.id}_data.bin', 'wb') as f:
            pickle.dump(user_check_, f)
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check = pickle.load(f)
        embed = discord.Embed(color = 0x2F3136)
        embed.add_field(name = "> ``🌷숙제 도우미``", value = f"> ``🌷{user_check['name']}``", inline = False)
        embed.add_field(name = "``🌷일일 에포나``", value = f"``{user_check['_일일 에포나']}``", inline = True)
        embed.add_field(name = "``🌷가디언 영혼``", value = f"``{user_check['_가디언 영혼']}``", inline = True)
        embed.add_field(name = "``🌷카오스 던전``", value = f"``{user_check['_카오스 던전']}``", inline = True)
        embed.add_field(name = "``🌷발탄``", value = f"``{user_check['_발탄']}``", inline = True)
        embed.add_field(name = "``🌷비아키스``", value = f"``{user_check['_비아키스']}``", inline = True)
        embed.add_field(name = "``🌷쿠크세이튼``", value = f"``{user_check['_쿠크세이튼']}``", inline = True)
        embed.add_field(name = "``🌷아브렐슈드``", value = f"``{user_check['_아브렐슈드']}``", inline = True)
        embed.add_field(name = "``🌷아르고스``", value = f"``{user_check['_아르고스']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        embed.add_field(name = "``🌷도전 어비스 던전``", value = f"``{user_check['_도전 어비스']}``", inline = True)
        embed.add_field(name = "``🌷도전 레이드``", value = f"``{user_check['_도전 레이드']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        components_new = [
            create_button(label = "일일", style = 3, custom_id = 'check_1'), 
            create_button(label = "주간", style = 1, custom_id = 'check_2'),
            create_button(label = "초기화", style = 4, custom_id = 'check_del')
        ]
        action_row = create_actionrow(*components_new)
        await ctx.edit_origin(embed = embed, components = [action_row])
    except:
        await ctx.reply(content = '``🌷먼저 캐릭터 등록을 해주세요..!``') 

@Slash.component_callback()
async def check_2_2_2(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    try:
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check_ = pickle.load(f)
        user_check_['_비아키스'] = '2관문 클리어'
        with open(f'user/{ctx.author.id}_data.bin', 'wb') as f:
            pickle.dump(user_check_, f)
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check = pickle.load(f)
        embed = discord.Embed(color = 0x2F3136)
        embed.add_field(name = "> ``🌷숙제 도우미``", value = f"> ``🌷{user_check['name']}``", inline = False)
        embed.add_field(name = "``🌷일일 에포나``", value = f"``{user_check['_일일 에포나']}``", inline = True)
        embed.add_field(name = "``🌷가디언 영혼``", value = f"``{user_check['_가디언 영혼']}``", inline = True)
        embed.add_field(name = "``🌷카오스 던전``", value = f"``{user_check['_카오스 던전']}``", inline = True)
        embed.add_field(name = "``🌷발탄``", value = f"``{user_check['_발탄']}``", inline = True)
        embed.add_field(name = "``🌷비아키스``", value = f"``{user_check['_비아키스']}``", inline = True)
        embed.add_field(name = "``🌷쿠크세이튼``", value = f"``{user_check['_쿠크세이튼']}``", inline = True)
        embed.add_field(name = "``🌷아브렐슈드``", value = f"``{user_check['_아브렐슈드']}``", inline = True)
        embed.add_field(name = "``🌷아르고스``", value = f"``{user_check['_아르고스']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        embed.add_field(name = "``🌷도전 어비스 던전``", value = f"``{user_check['_도전 어비스']}``", inline = True)
        embed.add_field(name = "``🌷도전 레이드``", value = f"``{user_check['_도전 레이드']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        components_new = [
            create_button(label = "일일", style = 3, custom_id = 'check_1'), 
            create_button(label = "주간", style = 1, custom_id = 'check_2'),
            create_button(label = "초기화", style = 4, custom_id = 'check_del')
        ]
        action_row = create_actionrow(*components_new)
        await ctx.edit_origin(embed = embed, components = [action_row])
    except:
        await ctx.reply(content = '``🌷먼저 캐릭터 등록을 해주세요..!``') 

@Slash.component_callback()
async def check_2_2_3(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    try:
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check_ = pickle.load(f)
        user_check_['_비아키스'] = '3관문 클리어'
        with open(f'user/{ctx.author.id}_data.bin', 'wb') as f:
            pickle.dump(user_check_, f)
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check = pickle.load(f)
        embed = discord.Embed(color = 0x2F3136)
        embed.add_field(name = "> ``🌷숙제 도우미``", value = f"> ``🌷{user_check['name']}``", inline = False)
        embed.add_field(name = "``🌷일일 에포나``", value = f"``{user_check['_일일 에포나']}``", inline = True)
        embed.add_field(name = "``🌷가디언 영혼``", value = f"``{user_check['_가디언 영혼']}``", inline = True)
        embed.add_field(name = "``🌷카오스 던전``", value = f"``{user_check['_카오스 던전']}``", inline = True)
        embed.add_field(name = "``🌷발탄``", value = f"``{user_check['_발탄']}``", inline = True)
        embed.add_field(name = "``🌷비아키스``", value = f"``{user_check['_비아키스']}``", inline = True)
        embed.add_field(name = "``🌷쿠크세이튼``", value = f"``{user_check['_쿠크세이튼']}``", inline = True)
        embed.add_field(name = "``🌷아브렐슈드``", value = f"``{user_check['_아브렐슈드']}``", inline = True)
        embed.add_field(name = "``🌷아르고스``", value = f"``{user_check['_아르고스']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        embed.add_field(name = "``🌷도전 어비스 던전``", value = f"``{user_check['_도전 어비스']}``", inline = True)
        embed.add_field(name = "``🌷도전 레이드``", value = f"``{user_check['_도전 레이드']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        components_new = [
            create_button(label = "일일", style = 3, custom_id = 'check_1'), 
            create_button(label = "주간", style = 1, custom_id = 'check_2'),
            create_button(label = "초기화", style = 4, custom_id = 'check_del')
        ]
        action_row = create_actionrow(*components_new)
        await ctx.edit_origin(embed = embed, components = [action_row])
    except:
        await ctx.reply(content = '``🌷먼저 캐릭터 등록을 해주세요..!``')         

@Slash.component_callback()
async def check_2_3_1(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    try:
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check_ = pickle.load(f)
        user_check_['_쿠크세이튼'] = '1관문 클리어'
        with open(f'user/{ctx.author.id}_data.bin', 'wb') as f:
            pickle.dump(user_check_, f)
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check = pickle.load(f)
        embed = discord.Embed(color = 0x2F3136)
        embed.add_field(name = "> ``🌷숙제 도우미``", value = f"> ``🌷{user_check['name']}``", inline = False)
        embed.add_field(name = "``🌷일일 에포나``", value = f"``{user_check['_일일 에포나']}``", inline = True)
        embed.add_field(name = "``🌷가디언 영혼``", value = f"``{user_check['_가디언 영혼']}``", inline = True)
        embed.add_field(name = "``🌷카오스 던전``", value = f"``{user_check['_카오스 던전']}``", inline = True)
        embed.add_field(name = "``🌷발탄``", value = f"``{user_check['_발탄']}``", inline = True)
        embed.add_field(name = "``🌷비아키스``", value = f"``{user_check['_비아키스']}``", inline = True)
        embed.add_field(name = "``🌷쿠크세이튼``", value = f"``{user_check['_쿠크세이튼']}``", inline = True)
        embed.add_field(name = "``🌷아브렐슈드``", value = f"``{user_check['_아브렐슈드']}``", inline = True)
        embed.add_field(name = "``🌷아르고스``", value = f"``{user_check['_아르고스']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        embed.add_field(name = "``🌷도전 어비스 던전``", value = f"``{user_check['_도전 어비스']}``", inline = True)
        embed.add_field(name = "``🌷도전 레이드``", value = f"``{user_check['_도전 레이드']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        components_new = [
            create_button(label = "일일", style = 3, custom_id = 'check_1'), 
            create_button(label = "주간", style = 1, custom_id = 'check_2'),
            create_button(label = "초기화", style = 4, custom_id = 'check_del')
        ]
        action_row = create_actionrow(*components_new)
        await ctx.edit_origin(embed = embed, components = [action_row])
    except:
        await ctx.reply(content = '``🌷먼저 캐릭터 등록을 해주세요..!``') 

@Slash.component_callback()
async def check_2_3_2(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    try:
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check_ = pickle.load(f)
        user_check_['_쿠크세이튼'] = '2관문 클리어'
        with open(f'user/{ctx.author.id}_data.bin', 'wb') as f:
            pickle.dump(user_check_, f)
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check = pickle.load(f)
        embed = discord.Embed(color = 0x2F3136)
        embed.add_field(name = "> ``🌷숙제 도우미``", value = f"> ``🌷{user_check['name']}``", inline = False)
        embed.add_field(name = "``🌷일일 에포나``", value = f"``{user_check['_일일 에포나']}``", inline = True)
        embed.add_field(name = "``🌷가디언 영혼``", value = f"``{user_check['_가디언 영혼']}``", inline = True)
        embed.add_field(name = "``🌷카오스 던전``", value = f"``{user_check['_카오스 던전']}``", inline = True)
        embed.add_field(name = "``🌷발탄``", value = f"``{user_check['_발탄']}``", inline = True)
        embed.add_field(name = "``🌷비아키스``", value = f"``{user_check['_비아키스']}``", inline = True)
        embed.add_field(name = "``🌷쿠크세이튼``", value = f"``{user_check['_쿠크세이튼']}``", inline = True)
        embed.add_field(name = "``🌷아브렐슈드``", value = f"``{user_check['_아브렐슈드']}``", inline = True)
        embed.add_field(name = "``🌷아르고스``", value = f"``{user_check['_아르고스']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        embed.add_field(name = "``🌷도전 어비스 던전``", value = f"``{user_check['_도전 어비스']}``", inline = True)
        embed.add_field(name = "``🌷도전 레이드``", value = f"``{user_check['_도전 레이드']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        components_new = [
            create_button(label = "일일", style = 3, custom_id = 'check_1'), 
            create_button(label = "주간", style = 1, custom_id = 'check_2'),
            create_button(label = "초기화", style = 4, custom_id = 'check_del')
        ]
        action_row = create_actionrow(*components_new)
        await ctx.edit_origin(embed = embed, components = [action_row])
    except:
        await ctx.reply(content = '``🌷먼저 캐릭터 등록을 해주세요..!``') 

@Slash.component_callback()
async def check_2_3_3(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    try:
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check_ = pickle.load(f)
        user_check_['_쿠크세이튼'] = '3관문 클리어'
        with open(f'user/{ctx.author.id}_data.bin', 'wb') as f:
            pickle.dump(user_check_, f)
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check = pickle.load(f)
        embed = discord.Embed(color = 0x2F3136)
        embed.add_field(name = "> ``🌷숙제 도우미``", value = f"> ``🌷{user_check['name']}``", inline = False)
        embed.add_field(name = "``🌷일일 에포나``", value = f"``{user_check['_일일 에포나']}``", inline = True)
        embed.add_field(name = "``🌷가디언 영혼``", value = f"``{user_check['_가디언 영혼']}``", inline = True)
        embed.add_field(name = "``🌷카오스 던전``", value = f"``{user_check['_카오스 던전']}``", inline = True)
        embed.add_field(name = "``🌷발탄``", value = f"``{user_check['_발탄']}``", inline = True)
        embed.add_field(name = "``🌷비아키스``", value = f"``{user_check['_비아키스']}``", inline = True)
        embed.add_field(name = "``🌷쿠크세이튼``", value = f"``{user_check['_쿠크세이튼']}``", inline = True)
        embed.add_field(name = "``🌷아브렐슈드``", value = f"``{user_check['_아브렐슈드']}``", inline = True)
        embed.add_field(name = "``🌷아르고스``", value = f"``{user_check['_아르고스']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        embed.add_field(name = "``🌷도전 어비스 던전``", value = f"``{user_check['_도전 어비스']}``", inline = True)
        embed.add_field(name = "``🌷도전 레이드``", value = f"``{user_check['_도전 레이드']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        components_new = [
            create_button(label = "일일", style = 3, custom_id = 'check_1'), 
            create_button(label = "주간", style = 1, custom_id = 'check_2'),
            create_button(label = "초기화", style = 4, custom_id = 'check_del')
        ]
        action_row = create_actionrow(*components_new)
        await ctx.edit_origin(embed = embed, components = [action_row])
    except:
        await ctx.reply(content = '``🌷먼저 캐릭터 등록을 해주세요..!``')  

@Slash.component_callback()
async def check_2_4_1(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    try:
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check_ = pickle.load(f)
        user_check_['_아브렐슈드'] = '1~2관문 클리어'
        with open(f'user/{ctx.author.id}_data.bin', 'wb') as f:
            pickle.dump(user_check_, f)
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check = pickle.load(f)
        embed = discord.Embed(color = 0x2F3136)
        embed.add_field(name = "> ``🌷숙제 도우미``", value = f"> ``🌷{user_check['name']}``", inline = False)
        embed.add_field(name = "``🌷일일 에포나``", value = f"``{user_check['_일일 에포나']}``", inline = True)
        embed.add_field(name = "``🌷가디언 영혼``", value = f"``{user_check['_가디언 영혼']}``", inline = True)
        embed.add_field(name = "``🌷카오스 던전``", value = f"``{user_check['_카오스 던전']}``", inline = True)
        embed.add_field(name = "``🌷발탄``", value = f"``{user_check['_발탄']}``", inline = True)
        embed.add_field(name = "``🌷비아키스``", value = f"``{user_check['_비아키스']}``", inline = True)
        embed.add_field(name = "``🌷쿠크세이튼``", value = f"``{user_check['_쿠크세이튼']}``", inline = True)
        embed.add_field(name = "``🌷아브렐슈드``", value = f"``{user_check['_아브렐슈드']}``", inline = True)
        embed.add_field(name = "``🌷아르고스``", value = f"``{user_check['_아르고스']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        embed.add_field(name = "``🌷도전 어비스 던전``", value = f"``{user_check['_도전 어비스']}``", inline = True)
        embed.add_field(name = "``🌷도전 레이드``", value = f"``{user_check['_도전 레이드']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        components_new = [
            create_button(label = "일일", style = 3, custom_id = 'check_1'), 
            create_button(label = "주간", style = 1, custom_id = 'check_2'),
            create_button(label = "초기화", style = 4, custom_id = 'check_del')
        ]
        action_row = create_actionrow(*components_new)
        await ctx.edit_origin(embed = embed, components = [action_row])
    except:
        await ctx.reply(content = '``🌷먼저 캐릭터 등록을 해주세요..!``')                        

@Slash.component_callback()
async def check_2_4_2(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    try:
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check_ = pickle.load(f)
        user_check_['_아브렐슈드'] = '3~4관문 클리어'
        with open(f'user/{ctx.author.id}_data.bin', 'wb') as f:
            pickle.dump(user_check_, f)
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check = pickle.load(f)
        embed = discord.Embed(color = 0x2F3136)
        embed.add_field(name = "> ``🌷숙제 도우미``", value = f"> ``🌷{user_check['name']}``", inline = False)
        embed.add_field(name = "``🌷일일 에포나``", value = f"``{user_check['_일일 에포나']}``", inline = True)
        embed.add_field(name = "``🌷가디언 영혼``", value = f"``{user_check['_가디언 영혼']}``", inline = True)
        embed.add_field(name = "``🌷카오스 던전``", value = f"``{user_check['_카오스 던전']}``", inline = True)
        embed.add_field(name = "``🌷발탄``", value = f"``{user_check['_발탄']}``", inline = True)
        embed.add_field(name = "``🌷비아키스``", value = f"``{user_check['_비아키스']}``", inline = True)
        embed.add_field(name = "``🌷쿠크세이튼``", value = f"``{user_check['_쿠크세이튼']}``", inline = True)
        embed.add_field(name = "``🌷아브렐슈드``", value = f"``{user_check['_아브렐슈드']}``", inline = True)
        embed.add_field(name = "``🌷아르고스``", value = f"``{user_check['_아르고스']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        embed.add_field(name = "``🌷도전 어비스 던전``", value = f"``{user_check['_도전 어비스']}``", inline = True)
        embed.add_field(name = "``🌷도전 레이드``", value = f"``{user_check['_도전 레이드']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        components_new = [
            create_button(label = "일일", style = 3, custom_id = 'check_1'), 
            create_button(label = "주간", style = 1, custom_id = 'check_2'),
            create_button(label = "초기화", style = 4, custom_id = 'check_del')
        ]
        action_row = create_actionrow(*components_new)
        await ctx.edit_origin(embed = embed, components = [action_row])
    except:
        await ctx.reply(content = '``🌷먼저 캐릭터 등록을 해주세요..!``')

@Slash.component_callback()
async def check_2_4_3(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    try:
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check_ = pickle.load(f)
        user_check_['_아브렐슈드'] = '5~6관문 클리어'
        with open(f'user/{ctx.author.id}_data.bin', 'wb') as f:
            pickle.dump(user_check_, f)
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check = pickle.load(f)
        embed = discord.Embed(color = 0x2F3136)
        embed.add_field(name = "> ``🌷숙제 도우미``", value = f"> ``🌷{user_check['name']}``", inline = False)
        embed.add_field(name = "``🌷일일 에포나``", value = f"``{user_check['_일일 에포나']}``", inline = True)
        embed.add_field(name = "``🌷가디언 영혼``", value = f"``{user_check['_가디언 영혼']}``", inline = True)
        embed.add_field(name = "``🌷카오스 던전``", value = f"``{user_check['_카오스 던전']}``", inline = True)
        embed.add_field(name = "``🌷발탄``", value = f"``{user_check['_발탄']}``", inline = True)
        embed.add_field(name = "``🌷비아키스``", value = f"``{user_check['_비아키스']}``", inline = True)
        embed.add_field(name = "``🌷쿠크세이튼``", value = f"``{user_check['_쿠크세이튼']}``", inline = True)
        embed.add_field(name = "``🌷아브렐슈드``", value = f"``{user_check['_아브렐슈드']}``", inline = True)
        embed.add_field(name = "``🌷아르고스``", value = f"``{user_check['_아르고스']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        embed.add_field(name = "``🌷도전 어비스 던전``", value = f"``{user_check['_도전 어비스']}``", inline = True)
        embed.add_field(name = "``🌷도전 레이드``", value = f"``{user_check['_도전 레이드']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        components_new = [
            create_button(label = "일일", style = 3, custom_id = 'check_1'), 
            create_button(label = "주간", style = 1, custom_id = 'check_2'),
            create_button(label = "초기화", style = 4, custom_id = 'check_del')
        ]
        action_row = create_actionrow(*components_new)
        await ctx.edit_origin(embed = embed, components = [action_row])
    except:
        await ctx.reply(content = '``🌷먼저 캐릭터 등록을 해주세요..!``')     

@Slash.component_callback()
async def check_del(ctx: ComponentContext):
    await ctx.defer(edit_origin=True)
    components_new = [
        create_button(label = "일일", style = 4, custom_id = 'check_del_1'), 
        create_button(label = "주간", style = 4, custom_id = 'check_del_2'),
        create_button(label = "모두", style = 4, custom_id = 'check_del_3')
        ]
    action_row = create_actionrow(*components_new)
    await ctx.edit_origin(components = [action_row])  

@Slash.component_callback()
async def check_del_1(ctx: ComponentContext):
    await ctx.defer(edit_origin=True)
    try:
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_del_check = pickle.load(f)
        user_del_check['date'] = datetime.datetime.now().day
        user_del_check['_일일 에포나'] = '0/3'
        user_del_check['_가디언 영혼'] = '0/2'
        user_del_check['_카오스 던전'] = '0/2'
        with open(f'user/{ctx.author.id}_data.bin', 'wb') as f:
            pickle.dump(user_del_check, f)
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check = pickle.load(f)
        embed = discord.Embed(color = 0x2F3136)
        embed.add_field(name = "> ``🌷숙제 도우미``", value = f"> ``🌷{user_check['name']}``", inline = False)
        embed.add_field(name = "``🌷일일 에포나``", value = f"``{user_check['_일일 에포나']}``", inline = True)
        embed.add_field(name = "``🌷가디언 영혼``", value = f"``{user_check['_가디언 영혼']}``", inline = True)
        embed.add_field(name = "``🌷카오스 던전``", value = f"``{user_check['_카오스 던전']}``", inline = True)
        embed.add_field(name = "``🌷발탄``", value = f"``{user_check['_발탄']}``", inline = True)
        embed.add_field(name = "``🌷비아키스``", value = f"``{user_check['_비아키스']}``", inline = True)
        embed.add_field(name = "``🌷쿠크세이튼``", value = f"``{user_check['_쿠크세이튼']}``", inline = True)
        embed.add_field(name = "``🌷아브렐슈드``", value = f"``{user_check['_아브렐슈드']}``", inline = True)
        embed.add_field(name = "``🌷아르고스``", value = f"``{user_check['_아르고스']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        embed.add_field(name = "``🌷도전 어비스 던전``", value = f"``{user_check['_도전 어비스']}``", inline = True)
        embed.add_field(name = "``🌷도전 레이드``", value = f"``{user_check['_도전 레이드']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        components_new = [
            create_button(label = "일일", style = 3, custom_id = 'check_1'), 
            create_button(label = "주간", style = 1, custom_id = 'check_2'),
            create_button(label = "초기화", style = 4, custom_id = 'check_del')
        ]
        action_row = create_actionrow(*components_new)
        await ctx.edit_origin(embed = embed, components = [action_row])     
    except:
        await ctx.reply(content = '``🌷캐릭터 등록이 되어 있지 않아요..!``')

@Slash.component_callback()
async def check_del_2(ctx: ComponentContext):
    await ctx.defer(edit_origin=True)
    try:
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_del_check = pickle.load(f)
        user_del_check['date'] = datetime.datetime.now().day
        user_del_check['_발탄'] = '관문 진행도가 없습니다.'
        user_del_check['_비아키스'] = '관문 진행도가 없습니다.'
        user_del_check['_쿠크세이튼'] = '관문 진행도가 없습니다.'
        user_del_check['_아브렐슈드'] = '관문 진행도가 없습니다.'
        user_del_check['_아르고스'] = '관문 진행도가 없습니다.'
        user_del_check['_도전 어비스'] = '0/2'
        user_del_check['_도전 레이드'] = '0/3'
        with open(f'user/{ctx.author.id}_data.bin', 'wb') as f:
            pickle.dump(user_del_check, f)
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check = pickle.load(f)
        embed = discord.Embed(color = 0x2F3136)
        embed.add_field(name = "> ``🌷숙제 도우미``", value = f"> ``🌷{user_check['name']}``", inline = False)
        embed.add_field(name = "``🌷일일 에포나``", value = f"``{user_check['_일일 에포나']}``", inline = True)
        embed.add_field(name = "``🌷가디언 영혼``", value = f"``{user_check['_가디언 영혼']}``", inline = True)
        embed.add_field(name = "``🌷카오스 던전``", value = f"``{user_check['_카오스 던전']}``", inline = True)
        embed.add_field(name = "``🌷발탄``", value = f"``{user_check['_발탄']}``", inline = True)
        embed.add_field(name = "``🌷비아키스``", value = f"``{user_check['_비아키스']}``", inline = True)
        embed.add_field(name = "``🌷쿠크세이튼``", value = f"``{user_check['_쿠크세이튼']}``", inline = True)
        embed.add_field(name = "``🌷아브렐슈드``", value = f"``{user_check['_아브렐슈드']}``", inline = True)
        embed.add_field(name = "``🌷아르고스``", value = f"``{user_check['_아르고스']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        embed.add_field(name = "``🌷도전 어비스 던전``", value = f"``{user_check['_도전 어비스']}``", inline = True)
        embed.add_field(name = "``🌷도전 레이드``", value = f"``{user_check['_도전 레이드']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        components_new = [
            create_button(label = "일일", style = 3, custom_id = 'check_1'), 
            create_button(label = "주간", style = 1, custom_id = 'check_2'),
            create_button(label = "초기화", style = 4, custom_id = 'check_del')
        ]
        action_row = create_actionrow(*components_new)
        await ctx.edit_origin(embed = embed, components = [action_row])    
    except:
        await ctx.reply(content = '``🌷캐릭터 등록이 되어 있지 않아요..!``')

@Slash.component_callback()
async def check_del_3(ctx: ComponentContext):
    await ctx.defer(edit_origin=True)
    try:
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_del_check = pickle.load(f)
        user_del_check['date'] = datetime.datetime.now().day
        user_del_check['_일일 에포나'] = '0/3'
        user_del_check['_가디언 영혼'] = '0/2'
        user_del_check['_카오스 던전'] = '0/2'
        user_del_check['_발탄'] = '관문 진행도가 없습니다.'
        user_del_check['_비아키스'] = '관문 진행도가 없습니다.'
        user_del_check['_쿠크세이튼'] = '관문 진행도가 없습니다.'
        user_del_check['_아브렐슈드'] = '관문 진행도가 없습니다.'
        user_del_check['_아르고스'] = '관문 진행도가 없습니다.'
        user_del_check['_도전 어비스'] = '0/2'
        user_del_check['_도전 레이드'] = '0/3'
        with open(f'user/{ctx.author.id}_data.bin', 'wb') as f:
            pickle.dump(user_del_check, f)
        with open(f'user/{ctx.author.id}_data.bin', 'rb') as f:
            user_check = pickle.load(f)
        embed = discord.Embed(color = 0x2F3136)
        embed.add_field(name = "> ``🌷숙제 도우미``", value = f"> ``🌷{user_check['name']}``", inline = False)
        embed.add_field(name = "``🌷일일 에포나``", value = f"``{user_check['_일일 에포나']}``", inline = True)
        embed.add_field(name = "``🌷가디언 영혼``", value = f"``{user_check['_가디언 영혼']}``", inline = True)
        embed.add_field(name = "``🌷카오스 던전``", value = f"``{user_check['_카오스 던전']}``", inline = True)
        embed.add_field(name = "``🌷발탄``", value = f"``{user_check['_발탄']}``", inline = True)
        embed.add_field(name = "``🌷비아키스``", value = f"``{user_check['_비아키스']}``", inline = True)
        embed.add_field(name = "``🌷쿠크세이튼``", value = f"``{user_check['_쿠크세이튼']}``", inline = True)
        embed.add_field(name = "``🌷아브렐슈드``", value = f"``{user_check['_아브렐슈드']}``", inline = True)
        embed.add_field(name = "``🌷아르고스``", value = f"``{user_check['_아르고스']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        embed.add_field(name = "``🌷도전 어비스 던전``", value = f"``{user_check['_도전 어비스']}``", inline = True)
        embed.add_field(name = "``🌷도전 레이드``", value = f"``{user_check['_도전 레이드']}``", inline = True)
        embed.add_field(name = "⠀", value = "⠀", inline = True)
        components_new = [
            create_button(label = "일일", style = 3, custom_id = 'check_1'), 
            create_button(label = "주간", style = 1, custom_id = 'check_2'),
            create_button(label = "초기화", style = 4, custom_id = 'check_del')
        ]
        action_row = create_actionrow(*components_new)
        await ctx.edit_origin(embed = embed, components = [action_row])    
    except:
        await ctx.reply(content = '``🌷캐릭터 등록이 되어 있지 않아요..!``')
        
Seagami.run(Token)
