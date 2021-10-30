import discord
import asyncio
import pickle
import random
import os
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
            for count in range(10):
                try:
                    embed.add_field(name = "```👑각인```", value = f"``{Seagami_.ability_engrave[f'ability_engrave{count}']}``", inline = True)
                except Exception:
                    continue
            components_ = [create_button(label = "바로가기", style = 5, url = f'https://lostark.game.onstove.com/Profile/Character/{캐릭터명}')]
            action_row = create_actionrow(*components_)
            await ctx.reply(embed = embed, components = [action_row])
            for count_1 in range(8):
                try:
                    del Seagami_.ability_engrave[f'ability_engrave{count_1}']
                except Exception:
                    continue
            for count_2 in range(12):
                try:
                    del Seagami_.ability_battle[f'ability_battle{count_2}']
                except Exception:
                    continue
            del Seagami_.class_info['class']
            del Seagami_.Level_['Level']
            del Seagami_.expedition_Level['expedition']
            del Seagami_.item_Level['item_Level']
            del Seagami_.name_['name']
        else:
            await ctx.reply('``🌷현재 로스트아크가 점검중 인 것 같아요..``')
            for count_1 in range(8):
                try:
                    del Seagami_.ability_engrave[f'ability_engrave{count_1}']
                except Exception:
                    continue
            for count_2 in range(12):
                try:
                    del Seagami_.ability_battle[f'ability_battle{count_2}']
                except Exception:
                    continue
            del Seagami_.class_info['class']
            del Seagami_.Level_['Level']
            del Seagami_.expedition_Level['expedition']
            del Seagami_.item_Level['item_Level']
            del Seagami_.name_['name']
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
        
@Slash.slash(name="품질", description="품질 업그레이드를 진행할 수 있어요!")
async def data_u(ctx: SlashContext):
    await ctx.defer(hidden = True)
    with open('data_channel_c.bin', 'rb') as f:
        channel_c = pickle.load(f)
    if ctx.channel.id in channel_c:
        if os.path.isfile(f'user/{ctx.author.id}.bin') is True:
            with open(f'user/{ctx.author.id}.bin', 'rb') as f:
                data_ = pickle.load(f)
            components_new = [create_button(label = "업그레이드", style = 1, custom_id = 'cat__u', disabled = False),
            create_button(label = "자랑하기", style = 3, custom_id = 'cat_u_a'),
            create_button(label = "초기화", style = 4, custom_id = 'cat_u_del')]
            action_row = create_actionrow(*components_new)
            await ctx.reply(content = f"``🌷{ctx.author.name}님의 현재 품질은 {data_['num']} 입니다.``", components = [action_row])
        else:
            components_new = [create_button(label = "시작하기", style = 1, custom_id = 'cat__c', disabled = False)]
            action_row = create_actionrow(*components_new)
            await ctx.reply(content = f"``🌷{ctx.author.name}님, 품질 업그레이드를 하시려면 아래의 버튼을 눌러주세요.``", components = [action_row])
    else:
        await ctx.reply(content = '``🌷해당 명령어는 이 채널에서 작동하지 않거나, 명령어 채널을 설정해 주셔야 해요.``')        
        
@Slash.component_callback()
async def cat__c(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    A = [0,1,2,3,4,5,6,7,8,9,10]
    B = [11,12,13,14,15,16,17,18,19,20]
    C = [21,22,23,24,25,26,27,28,29,30]
    D = [31,32,33,34,35,36,37,38,39,40]
    E = [41,42,43,44,45,46,47,48,49,50]
    F = [51,52,53,54,55,56,57,58,59,60]
    G = [61,62,63,64,65,66,67,68,69,70]
    H = [71,72,73,74,75,76,77,78,79,80]
    I = [81,82,83,84,85,86,87,88,89,90]
    J = [91,92,93,94,95,96,97,98,99,100]
    samples = random.choices([A,B,C,D,E,F,G,H,I,J], weights=[25.19, 21.41, 17.63, 13.86, 10.07, 6.30, 2.52, 1.26, 1.00, 0.76])
    choice_s = random.choice(samples)
    choice_c = random.choice(choice_s)
    data_n = {'f_count' : 0, 'count' : 0, 'num' : choice_c}
    try:
        with open(f'user/{ctx.author.id}.bin', 'wb') as f:
            pickle.dump(data_n, f)
        components_new = [create_button(label = "업그레이드", style = 1, custom_id = 'cat__u', disabled = False),
        create_button(label = "자랑하기", style = 3, custom_id = 'cat_u_a'),
        create_button(label = "초기화", style = 4, custom_id = 'cat_u_del')]
        action_row = create_actionrow(*components_new)
        await ctx.edit_origin(content = f"``🌷{ctx.author.name}님의 현재 품질 : {choice_c} ``", components = [action_row])
    except:
        await ctx.reply(content = f"``🌷{ctx.author.name}님의 데이터가 없습니다.``")

@Slash.component_callback()
async def cat_u_a(ctx: ComponentContext, edit_origin = True):
    await ctx.defer(hidden=False)
    try:
        with open(f'user/{ctx.author.id}.bin', 'rb') as f:
            data_ = pickle.load(f)
        await ctx.reply(content = f"``🌷{ctx.author.name}님이 품질 {data_['num']}을 {data_['count']}번 시도하여 달성하셨습니다!! 모두 축하해 주세요!!``")
    except:
        await ctx.reply(content = f"``🌷{ctx.author.name}님의 데이터가 없습니다.``")

@Slash.component_callback()
async def cat__u(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    components_new = [create_button(label = "1회", style = 1, custom_id = 'cat__1', disabled = False),
    create_button(label = "100회", style = 1, custom_id = 'cat__100'),
    create_button(label = "1000회", style = 1, custom_id = 'cat__1000')]
    action_row = create_actionrow(*components_new)
    await ctx.edit_origin(content = f"``🌷{ctx.author.name}님, 시행 횟수를 선택 해 주세요.``", components = [action_row])        
        
@Slash.component_callback()
async def cat__1(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    A = [0,1,2,3,4,5,6,7,8,9,10]
    B = [11,12,13,14,15,16,17,18,19,20]
    C = [21,22,23,24,25,26,27,28,29,30]
    D = [31,32,33,34,35,36,37,38,39,40]
    E = [41,42,43,44,45,46,47,48,49,50]
    F = [51,52,53,54,55,56,57,58,59,60]
    G = [61,62,63,64,65,66,67,68,69,70]
    H = [71,72,73,74,75,76,77,78,79,80]
    I = [81,82,83,84,85,86,87,88,89,90]
    J = [91,92,93,94,95,96,97,98,99,100]
    samples = random.choices([A,B,C,D,E,F,G,H,I,J], weights=[25.19, 21.41, 17.63, 13.86, 10.07, 6.30, 2.52, 1.26, 1.00, 0.76])
    choice_s = random.choice(samples)
    choice_ = random.choice(choice_s)
    try:
        with open(f'user/{ctx.author.id}.bin', 'rb') as f:
            data_ = pickle.load(f)
        if data_['num'] < choice_:
            data_['count'] = data_['count'] + 1
            components_new = [create_button(label = "업그레이드", style = 1, custom_id = 'cat__u', disabled = False),
            create_button(label = "자랑하기", style = 3, custom_id = 'cat_u_a'),
            create_button(label = "초기화", style = 4, custom_id = 'cat_u_del')]
            action_row = create_actionrow(*components_new)
            await ctx.edit_origin(content = f'``🌷업그레이드 성공! 품질 {data_["num"]} -> {choice_}``', components = [action_row])
            data_a = {'f_count' : 0, 'count' : data_['count'], 'num' : choice_}
            with open(f'user/{ctx.author.id}.bin', 'wb') as f: 
                pickle.dump(data_a, f)
        else:
            with open(f'user/{ctx.author.id}.bin', 'rb') as f:
                data_a_f = pickle.load(f)
            data_a_f['f_count'] = data_a_f['f_count'] + 1
            data_a_f['count'] = data_a_f['count'] + 1
            components_new = [create_button(label = "업그레이드", style = 1, custom_id = 'cat__u', disabled = False),
            create_button(label = "자랑하기", style = 3, custom_id = 'cat_u_a'),
            create_button(label = "초기화", style = 4, custom_id = 'cat_u_del')]
            action_row = create_actionrow(*components_new)
            await ctx.edit_origin(content = f'``🌷업그레이드 실패({data_a_f["f_count"]}회).. 현재 품질 -> {data_a_f["num"]}``', components = [action_row])
            with open(f'user/{ctx.author.id}.bin', 'wb') as f: 
                pickle.dump(data_a_f, f)
    except:
        pass

@Slash.component_callback()
async def cat__100(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    A = [0,1,2,3,4,5,6,7,8,9,10]
    B = [11,12,13,14,15,16,17,18,19,20]
    C = [21,22,23,24,25,26,27,28,29,30]
    D = [31,32,33,34,35,36,37,38,39,40]
    E = [41,42,43,44,45,46,47,48,49,50]
    F = [51,52,53,54,55,56,57,58,59,60]
    G = [61,62,63,64,65,66,67,68,69,70]
    H = [71,72,73,74,75,76,77,78,79,80]
    I = [81,82,83,84,85,86,87,88,89,90]
    J = [91,92,93,94,95,96,97,98,99,100]
    with open(f'user/{ctx.author.id}.bin', 'rb') as f:
        data_ = pickle.load(f)
    try:
        s = 0
        while s < 100:
            s = s + 1
            samples = random.choices([A,B,C,D,E,F,G,H,I,J], weights=[25.19, 21.41, 17.63, 13.86, 10.07, 6.30, 2.52, 1.26, 1.00, 0.76])
            choice_s = random.choice(samples)
            choice_ = random.choice(choice_s)
            if data_['num'] < choice_:
                print('시행 횟수', s)
                print('업그레이드 품질', choice_)
                print('기존 품질', data_['num'])
                components_new = [create_button(label = "업그레이드", style = 1, custom_id = 'cat__u', disabled = False),
                create_button(label = "자랑하기", style = 3, custom_id = 'cat_u_a'),
                create_button(label = "초기화", style = 4, custom_id = 'cat_u_del')]
                action_row = create_actionrow(*components_new)
                await ctx.edit_origin(content = f'``🌷업그레이드 성공!({s}회) 품질 {data_["num"]} -> {choice_}``', components = [action_row])
                data_a = {'f_count' : 0, 'count' : data_["count"] + s, 'num' : choice_}
                with open(f'user/{ctx.author.id}.bin', 'wb') as f: 
                    pickle.dump(data_a, f)
                break
        if s == 100:
            components_new = [create_button(label = "업그레이드", style = 1, custom_id = 'cat__u', disabled = False),
            create_button(label = "자랑하기", style = 3, custom_id = 'cat_u_a'),
            create_button(label = "초기화", style = 4, custom_id = 'cat_u_del')]
            action_row = create_actionrow(*components_new)
            await ctx.edit_origin(content = f'``🌷업그레이드 실패({data_["f_count"] + s}회).. 현재 품질 -> {data_["num"]}``', components = [action_row])
            data_f = {'f_count' : data_['f_count'] + s, 'count' : data_['count'] + s, 'num': data_["num"]}
            with open(f'user/{ctx.author.id}.bin', 'wb') as f: 
                pickle.dump(data_f, f)
    except:
        pass

@Slash.component_callback()
async def cat__1000(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    A = [0,1,2,3,4,5,6,7,8,9,10]
    B = [11,12,13,14,15,16,17,18,19,20]
    C = [21,22,23,24,25,26,27,28,29,30]
    D = [31,32,33,34,35,36,37,38,39,40]
    E = [41,42,43,44,45,46,47,48,49,50]
    F = [51,52,53,54,55,56,57,58,59,60]
    G = [61,62,63,64,65,66,67,68,69,70]
    H = [71,72,73,74,75,76,77,78,79,80]
    I = [81,82,83,84,85,86,87,88,89,90]
    J = [91,92,93,94,95,96,97,98,99,100]
    with open(f'user/{ctx.author.id}.bin', 'rb') as f:
        data_ = pickle.load(f)
    try:
        s = 0
        while s < 1000:
            s = s + 1
            samples = random.choices([A,B,C,D,E,F,G,H,I,J], weights=[25.19, 21.41, 17.63, 13.86, 10.07, 6.30, 2.52, 1.26, 1.00, 0.76])
            choice_s = random.choice(samples)
            choice_ = random.choice(choice_s)
            if data_['num'] < choice_:
                print('시행 횟수', s)
                print('업그레이드 품질', choice_)
                print('기존 품질', data_['num'])
                components_new = [create_button(label = "업그레이드", style = 1, custom_id = 'cat__u', disabled = False),
                create_button(label = "자랑하기", style = 3, custom_id = 'cat_u_a'),
                create_button(label = "초기화", style = 4, custom_id = 'cat_u_del')]
                action_row = create_actionrow(*components_new)
                await ctx.edit_origin(content = f'``🌷업그레이드 성공!({s}회) 품질 {data_["num"]} -> {choice_}``', components = [action_row])
                data_a = {'f_count' : 0, 'count' : data_["count"] + s, 'num' : choice_}
                with open(f'user/{ctx.author.id}.bin', 'wb') as f: 
                    pickle.dump(data_a, f)
                break
        if s == 1000:
            components_new = [create_button(label = "업그레이드", style = 1, custom_id = 'cat__u', disabled = False),
            create_button(label = "자랑하기", style = 3, custom_id = 'cat_u_a'),
            create_button(label = "초기화", style = 4, custom_id = 'cat_u_del')]
            action_row = create_actionrow(*components_new)
            await ctx.edit_origin(content = f'``🌷업그레이드 실패({data_["f_count"] + s}회).. 현재 품질 -> {data_["num"]}``', components = [action_row])
            data_f = {'f_count' : data_['f_count'] + s, 'count' : data_['count'] + s, 'num': data_["num"]}
            with open(f'user/{ctx.author.id}.bin', 'wb') as f: 
                pickle.dump(data_f, f)
    except:
        pass

@Slash.component_callback()
async def cat_u_del(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    try:
        os.remove(f'user/{ctx.author.id}.bin')
        components_new = [create_button(label = "다시 시작하기", style = 1, custom_id = 'cat__c', disabled = False)]
        action_row = create_actionrow(*components_new)
        await ctx.edit_origin(content = f'``🌷{ctx.author.name}님, 품질 초기화가 완료되었습니다.``', components = [action_row])
    except:
        await ctx.reply(content = f"``🌷{ctx.author.name}님의 데이터가 없습니다.``")  
  
Seagami.run(Token)
