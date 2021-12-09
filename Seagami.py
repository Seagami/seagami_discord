import discord
import asyncio
import requests
import pickle
import random
import os
import re
import m
from bs4 import BeautifulSoup
from discord import Intents
from discord.ext import commands
from discord_slash.context import *
from discord_slash import *
from discord_slash.utils.manage_components import *


# import 
token = m.main_token
Seagami = commands.Bot(command_prefix=' ', intents = Intents.all())
Slash = SlashCommand(Seagami, sync_commands = True)


# bot on
@Seagami.event
async def on_ready():
    await Seagami.change_presence(status=discord.Status.online)
    print('[알림]{}가 시작되었어요...'.format(Seagami.user.name))
    while True:
        try:
            with open('noticeData.bin', 'rb') as f:
                noticeData = pickle.load(f)
            with open('noticeData_check.bin', 'rb') as f:
                noticeData_check = pickle.load(f)
            with open('data_channel.bin', 'rb') as f:
                noticeChannel = pickle.load(f)
            for channels in noticeChannel:
                    try:
                        if noticeData['title'] == noticeData_check['title']:
                            pass
                        else:
                            embed = discord.Embed(color = 0x2F3136)
                            embed.add_field(name = "```🌷로스트아크 공지사항```", value = "``🌷로스트아크 점검 시, 츄니의 일부 기능을 사용할 수 없어요.``", inline = False)
                            embed.add_field(name = f"```{noticeData['title']}```", value = '``추가 정보를 확인하려면 아래의 바로가기 버튼을 눌러주세요.``', inline = False)
                            components_notice = [create_button(label = "바로가기", style = 5, url = f"{noticeData['Link']}")]
                            action_row = create_actionrow(*components_notice)
                            await Seagami.get_channel(channels).send(embed = embed, components = [action_row])
                    except Exception:
                        continue
        except Exception:
            pass
        with open('noticeData_check.bin', 'wb') as f:
            pickle.dump(noticeData, f)
        await asyncio.sleep(150)


# help, command commands
@Slash.slash(name="도움말", description="츄니의 도움말과 로스트아크 공지사항 알림을 설정할 수 있습니다.")
async def command_help(ctx: SlashContext):
    await ctx.defer(hidden=False)
    embed = discord.Embed(color = 0x2F3136)
    embed.add_field(name = f"> ``🌷츄니 봇 개발자``", value = f"> ``츄니#2863``", inline = True)
    embed.add_field(name = "> ``🌷함께 하는 서버``", value = f"> ``{len(Seagami.guilds)}개``", inline = True)
    embed.add_field(name = "> ``🌷사용 가능 명령어``", value = "> `` / 를 입력하세요.``", inline = True)
    embed.add_field(name = "``🌷로스트아크 공지사항 알림 설정``", value = "``채널에서 /도움말 사용 후 아래의 버튼을 눌러서 설정할 수 있습니다.``", inline = False)
    components = [
        create_button(label = "알림 채널설정", style = 1, custom_id = 'commandNotice', disabled = False), 
        create_button(label = "알림 채널변경", style = 4, custom_id = 'commandNotice_n')
        ]
    row = create_actionrow(*components)
    await ctx.reply(embed = embed, components = [row])

@Slash.component_callback()
async def commandNotice(ctx: ComponentContext):
    await ctx.defer(hidden=False)
    channelData = []
    channelData.clear()
    with open('data_channel.bin', 'rb') as f:
        channelData = pickle.load(f)
    if ctx.channel.id not in channelData:
        channelData.append(ctx.channel.id)
        try:
            with open('data_channel.bin', 'rb') as f:
                dataChannel = pickle.load(f)
            if ctx.channel.id not in dataChannel:
                with open('data_channel.bin', 'a') as f:
                    pickle.dump(ctx.channel.id, f)
                await ctx.reply(content = "``🌷알림 채널설정이 완료되었습니다.``")
            else:
                await ctx.reply(content = '``🌷이미 알림 채널로 설정되어있습니다.``')
        except:
            with open('data_channel.bin', 'wb') as f:
                pickle.dump(channelData, f)
            await ctx.reply(content = "``🌷알림 채널설정이 완료되었습니다.``")
    else:
        await ctx.reply(content = '``🌷이미 알림 채널로 설정되어있습니다.``')

@Slash.component_callback()
async def commandNotice_n(ctx: ComponentContext):
    await ctx.defer(hidden=False)
    channelData = []
    channelData.clear()
    try:
        with open('data_channel.bin', 'rb') as f:
            channelData = pickle.load(f)
        channelData.remove(ctx.channel.id)
        with open('data_channel.bin', 'wb') as f:
            pickle.dump(channelData, f)
        await ctx.reply(content = "``🌷알림 채널에서 제외되었습니다.``")
    except:
        await ctx.reply(content = "``🌷알림 채널로 설정되어 있지 않습니다.``")   


@Slash.slash(name="명령어", description="츄니의 명령어를 사용할 수 있는 채널을 지정해줄 수 있습니다.")
async def help_(ctx: SlashContext):
    await ctx.defer(hidden=False)
    embed = discord.Embed(color = 0x2F3136)
    embed.add_field(name = f"> ``🌷츄니 봇 개발자``", value = "> ``츄니#2863``", inline = True)
    embed.add_field(name = "> ``🌷함께 하는 서버``", value = f"> ``{len(Seagami.guilds)}개``", inline = True)
    embed.add_field(name = "> ``🌷사용 가능 명령어``", value = "> `` / 를 입력하세요.``", inline = True)
    embed.add_field(name = "``🌷명령어 채널 설정``", value = "``채널에서 /명령어 사용 후 아래의 버튼을 눌러서 설정할 수 있습니다.``", inline = False)
    components = [
        create_button(label = "명령어 채널설정", style = 1, custom_id = 'commandCommands', disabled = False), 
        create_button(label = "명령어 채널변경", style = 4, custom_id = 'commandCommands_n')
        ]
    row = create_actionrow(*components)
    await ctx.reply(embed = embed, components = [row])

@Slash.component_callback()
async def commandCommands(ctx: ComponentContext):
    await ctx.defer(hidden=False)
    channelData = []
    channelData.clear()
    with open('command_channel.bin', 'rb') as f:
        channelData = pickle.load(f)
    if ctx.channel.id not in channelData:
        channelData.append(ctx.channel.id)
        try:
            with open('command_channel.bin', 'rb') as f:
                dataChannel = pickle.load(f)
            if ctx.channel.id not in dataChannel:
                with open('command_channel.bin', 'a') as f:
                    pickle.dump(ctx.channel.id, f)
                await ctx.reply(content = "``🌷명령어 채널설정이 완료되었습니다.``")
            else:
                await ctx.reply(content = '``🌷이미 명령어 채널로 설정되어있습니다.``')
        except:
            with open('command_channel.bin', 'wb') as f:
                pickle.dump(channelData, f)
            await ctx.reply(content = "``🌷명령어 채널설정이 완료되었습니다.``")
    else:
        await ctx.reply(content = '``🌷이미 명령어 채널로 설정되어있습니다.``')

@Slash.component_callback()
async def commandCommands_n(ctx: ComponentContext):
    await ctx.defer(hidden=False)
    channelData = []
    channelData.clear()
    try:
        with open('command_channel.bin', 'rb') as f:
            channelData = pickle.load(f)
        channelData.remove(ctx.channel.id)
        with open('command_channel.bin', 'wb') as f:
            pickle.dump(channelData, f)
        await ctx.reply(content = "``🌷명령어 채널에서 제외되었습니다.``")
    except:
        await ctx.reply(content = "``🌷명령어 채널로 설정되어 있지 않습니다.``")       


# requests.get userData 
@Slash.slash(name="검색", description="츄니가 캐릭터 정보를 검색 해드립니다.")
async def commandSearch(ctx: SlashContext, 캐릭터명):
    await ctx.defer(hidden = False)
    with open('command_channel.bin', 'rb') as f:
        command_channel = pickle.load(f)
    if ctx.channel.id in command_channel:
        if len(캐릭터명.split(sep = ',')) >= 9:
            await ctx.reply(content = '``🌷한번에 최대 8캐릭터까지 검색 가능 합니다.``')
        else: 
            for e in 캐릭터명.split(sep = ','):
                try:
                    count = []
                    resource = requests.get(f'https://lostark.game.onstove.com/Profile/Character/{e}')
                    source = resource.text
                    soup = BeautifulSoup(source, 'lxml')
                    embed = discord.Embed(color = 0x2F3136)
                    embed.add_field(name = f"> ```🌷{e}```", value = f"> ``{soup.find('img', class_ = 'profile-character-info__img').attrs['alt']}``", inline = True)
                    embed.add_field(name = f"> ```📕아이템 레벨```", value = f"> ``Lv. {soup.find('div', class_='level-info2__expedition').text[12:]}``", inline = True)
                    if int(soup.find('div', class_ = 'slot6').attrs['data-grade']) == 7:
                            k = re.findall(r'"value": "<P ALIGN=\'CENTER\'><FONT COLOR=\'#3CF2E6\'>(.+?)</FONT></P>"', source, re.S)
                            for m in k:
                                if '+' in m:
                                    v = []
                                    v.append(m)
                                    embed.add_field(name = f"> ```📕무기 강화```", value = f"> ``에스더 {v[0]}``", inline = True)
                                    break
                                else:
                                    continue
                    elif int(soup.find('div', class_ = 'slot6').attrs['data-grade']) == 6:
                        k = re.findall(r'"value": "<P ALIGN=\'CENTER\'><FONT COLOR=\'#E3C7A1\'>(.+?)</FONT></P>"', source, re.S)
                        for m in k:
                            if '+' in m:
                                v = []
                                v.append(m)
                                embed.add_field(name = f"> ```📕무기 강화```", value = f"> ``{v[0]}``", inline = True)
                                break
                            else:
                                continue
                    elif int(soup.find('div', class_ = 'slot6').attrs['data-grade']) == 5:
                        k_1 = re.findall(r'"value": "<P ALIGN=\'CENTER\'><FONT COLOR=\'#FA5D00\'>(.+?)</FONT></P>"', source, re.S)
                        for m in k_1:
                            if '+' in m:
                                v = []
                                v.append(m)
                                embed.add_field(name = f"> ```📕무기 강화```", value = f"> ``{v[0]}``", inline = True)
                                break
                            else:
                                continue
                    elif int(soup.find('div', class_ = 'slot6').attrs['data-grade']) == 4:
                        k_2 = re.findall(r'"value": "<P ALIGN=\'CENTER\'><FONT COLOR=\'#F99200\'>(.+?)</FONT></P>"', source, re.S)
                        for m in k_2:
                            if '+' in m:
                                v = []
                                v.append(m)
                                embed.add_field(name = f"> ```📕무기 강화```", value = f"> ``{v[0]}``", inline = True)
                                break
                            else:
                                continue
                    elif int(soup.find('div', class_ = 'slot6').attrs['data-grade']) == 3:
                        k_3 = re.findall(r'"value": "<P ALIGN=\'CENTER\'><FONT COLOR=\'#ce43fc\'>(.+?)</FONT></P>"', source, re.S)
                        for m in k_3:
                            if '+' in m:
                                v = []
                                v.append(m)
                                embed.add_field(name = f"> ```📕무기 강화```", value = f"> ``{v[0]}``", inline = True)
                                break
                            else:
                                continue
                    elif int(soup.find('div', class_ = 'slot6').attrs['data-grade']) == 2:
                        k_4 = re.findall(r'"value": "<P ALIGN=\'CENTER\'><FONT COLOR=\'#00B0FA\'>(.+?)</FONT></P>"', source, re.S)
                        for m in k_4:
                            if '+' in m:
                                v = []
                                v.append(m)
                                embed.add_field(name = f"> ```📕무기 강화```", value = f"> ``{v[0]}``", inline = True)
                                break
                            else:
                                continue
                    else:
                        embed.add_field(name = f"> ```📕무기 강화```", value = f"> ``데이터가 없습니다.``", inline = True)
                    for x in [1, 3, 5, 7, 9, 11]:
                        if int(soup.find('div', class_ = 'profile-ability-battle').select('span')[x].text) >= 150:
                            count.append(x)
                            if x == 1:
                                embed.add_field(name = '```🔯치명```', value = f"``{soup.find('div', class_ = 'profile-ability-battle').select('span')[x].text}``")
                            elif x == 3:
                                embed.add_field(name = '```🔯특화```', value = f"``{soup.find('div', class_ = 'profile-ability-battle').select('span')[x].text}``")
                            elif x == 5:
                                embed.add_field(name = '```🔯제압```', value = f"``{soup.find('div', class_ = 'profile-ability-battle').select('span')[x].text}``")
                            elif x == 7:
                                embed.add_field(name = '```🔯신속```', value = f"``{soup.find('div', class_ = 'profile-ability-battle').select('span')[x].text}``")
                            elif x == 9:
                                embed.add_field(name = '```🔯인내```', value = f"``{soup.find('div', class_ = 'profile-ability-battle').select('span')[x].text}``")
                            elif x == 11:
                                embed.add_field(name = '```🔯숙련```', value = f"``{soup.find('div', class_ = 'profile-ability-battle').select('span')[x].text}``")
                        else:
                            continue
                    if len(count) == 2 or len(count) == 5:
                        embed.add_field(name = "⠀", value = f"⠀", inline = True)
                    for n in range(10):
                        try:
                            embed.add_field(name = "```👑각인```", value = f"``{soup.find('div', class_ = 'profile-ability-engrave').select('span')[n].text}``", inline = True)
                        except Exception:
                            if n == 5 or n == 10:
                                embed.add_field(name = "⠀", value = f"⠀", inline = True)
                                break
                        components = [
                        create_button(label = "바로가기", style = 5, url = f'https://lostark.game.onstove.com/Profile/Character/{e}')
                        ]
                    row = create_actionrow(*components)
                    await ctx.reply(embed = embed, components = [row])
                except Exception:
                    await ctx.reply(content = f'``🌷{e}의 정보를 찾을 수 없습니다. 올바르게 입력했는지 확인 해주세요.``')
                    continue
    else:
        await ctx.reply(content = '``🌷해당 명령어는 이 채널에서 작동하지 않거나, 명령어 채널을 설정해 주셔야 합니다.``')
        

# requests.get userData         
@Slash.slash(name="수집품", description="츄니가 캐릭터의 수집품 정보를 검색 해드립니다.")
async def commandSearch_n(ctx: SlashContext, 캐릭터명):
    await ctx.defer(hidden = False)
    with open('command_channel.bin', 'rb') as f:
        command_channel = pickle.load(f)
    if ctx.channel.id in command_channel:
        try:
            resource = requests.get(f'https://lostark.game.onstove.com/Profile/Character/{캐릭터명}')
            source = resource.text
        
            matched_1 = re.search(r'memberNo = (.*?);', source)
            matched_2 = re.search(r'pcId = (.*?);', source)
            matched_3 = re.search(r'worldNo = (.*?);', source)

            memberNo = matched_1.group(0)[12:-2]
            pcId = matched_2.group(0)[8:-2]
            worldNo = matched_3.group(0)[11:-2]

            data = {'memberNo': memberNo, 'worldNo': worldNo, 'pcId': pcId}
            resource_callback = requests.post('https://lostark.game.onstove.com/Profile/GetCollection', data)
            source_callback = resource_callback.content
            soup = BeautifulSoup(source_callback, 'lxml')

            embed = discord.Embed(color = 0x2F3136)
            embed.add_field(name = f"> ```🌷{캐릭터명}```", value = f"> ``🌷해당 캐릭터의 수집품 검색 결과입니다.``", inline = False)
            embed.add_field(name = "```🌷섬의 마음```", value = f"``{soup.find('div', id = 'lui-tab1-1').find('span', class_ = 'count').text} / 94개``", inline = True)
            embed.add_field(name = "```🌷오르페우스의 별```", value = f"``{soup.find('div', id = 'lui-tab1-2').find('span', class_ = 'count').text} / 7개``", inline = True)
            embed.add_field(name = "```🌷거인의 심장```", value = f"``{soup.find('div', id = 'lui-tab1-3').find('span', class_ = 'count').text} / 15개``", inline = True)
            embed.add_field(name = "```🌷위대한 미술품```", value = f"``{soup.find('div', id = 'lui-tab1-4').find('span', class_ = 'count').text} / 54개``", inline = True)
            embed.add_field(name = "```🌷모코코 씨앗```", value = f"``{soup.find('div', id = 'lui-tab1-5').find('span', class_ = 'count').text} / 1,238개``", inline = True)
            embed.add_field(name = "```🌷항해 모험물```", value = f"``{soup.find('div', id = 'lui-tab1-6').find('span', class_ = 'count').text} / 47개``", inline = True)
            embed.add_field(name = "```🌷세계수의 잎```", value = f"``{soup.find('div', id = 'lui-tab1-8').find('span', class_ = 'count').text} / 61개``", inline = True)
            embed.add_field(name = "```🌷이그네아의 징표```", value = f"``{soup.find('div', id = 'lui-tab1-7').find('span', class_ = 'count').text} / 14개``", inline = True)
            embed.add_field(name = "⠀", value = "⠀", inline = True)
            components = [
                create_button(label = "바로가기", style = 5, url = f'https://lostark.game.onstove.com/Profile/Character/{캐릭터명}')
                ]
            row = create_actionrow(*components)
            await ctx.reply(embed = embed, components = [row])
        except Exception:
            await ctx.reply(content = '``🌷캐릭터 정보를 찾을 수 없습니다.``')
    else:
        await ctx.reply(content = '``🌷해당 명령어는 이 채널에서 작동하지 않거나, 명령어 채널을 설정해 주셔야 합니다.``')


# commanders command  
@Slash.slash(name="군단장", description="츄니가 군단장 컨텐츠의 보상을 검색 해드립니다. (예시 : 발탄 노말)")
async def commandContent(ctx: SlashContext, 군단장):
    await ctx.defer(hidden = False)
    with open('command_channel.bin', 'rb') as f:
        command_channel = pickle.load(f)
    if ctx.channel.id in command_channel:
        if 군단장 == '발탄 노말':
            embed_1 = discord.Embed(color = 0x2F3136)
            embed_1.add_field(name = f"``🌷발탄(노말) 1관문``", value = f"``골드 : 800골드`` \n ``보상 : 뼈 1개`` \n ``더보기 : 뼈 1개``", inline = True)
            embed_1.add_field(name = f"``🌷발탄(노말) 2관문``", value = f"``골드 : 2500골드`` \n ``보상 : 뼈 1개`` \n ``더보기 : 뼈 2개``", inline = True)
            await ctx.reply(embed = embed_1)
        elif 군단장 == '발탄 하드':
            embed_2 = discord.Embed(color = 0x2F3136)
            embed_2.add_field(name = f"``🌷발탄(하드) 1관문``", value = f"``골드 : 1000골드`` \n ``보상 : 뼈 3개`` \n ``더보기 : 뼈 3개``", inline = True)
            embed_2.add_field(name = f"``🌷발탄(하드) 2관문``", value = f"``골드 : 3500골드`` \n ``보상 : 뼈 3개`` \n ``더보기 : 뼈 3개``", inline = True)
            await ctx.reply(embed = embed_2)
        elif 군단장 == '비아키스 노말' or 군단장 == '비아 노말':
            embed_3 = discord.Embed(color = 0x2F3136)
            embed_3.add_field(name = f"``💕비아키스(노말) 1관문``", value = f"``골드 : 500골드`` \n ``보상 : 날개 1개`` \n ``더보기 : 날개 1개``", inline = True)
            embed_3.add_field(name = f"``💕비아키스(노말) 2관문``", value = f"``골드 : 600골드`` \n ``보상 : 날개 1개`` \n ``더보기 : 날개 1개``", inline = True)
            embed_3.add_field(name = f"``💕비아키스(노말) 3관문``", value = f"``골드 : 2200골드`` \n ``보상 : 날개 1개`` \n ``더보기 : 날개 1개``", inline = True)
            await ctx.reply(embed = embed_3)
        elif 군단장 == '비아키스 하드' or 군단장 == '비아 하드':
            embed_4 = discord.Embed(color = 0x2F3136)
            embed_4.add_field(name = f"``💕비아키스(하드) 1관문``", value = f"``골드 : 500골드`` \n ``보상 : 날개 2개`` \n ``더보기 : 날개 2개``", inline = True)
            embed_4.add_field(name = f"``💕비아키스(하드) 2관문``", value = f"``골드 : 1000골드`` \n ``보상 : 날개 2개`` \n ``더보기 : 날개 2개``", inline = True)
            embed_4.add_field(name = f"``💕비아키스(하드) 3관문``", value = f"``골드 : 3000골드`` \n ``보상 : 날개 2개`` \n ``더보기 : 날개 2개``", inline = True)
            await ctx.reply(embed = embed_4)
        elif 군단장 == '쿠크 노말' or 군단장 == '쿠크세이튼 노말' or 군단장 == '쿠쿠 노말' or 군단장 == '쿠쿠세이튼 노말':
            embed_5 = discord.Embed(color = 0x2F3136)
            embed_5.add_field(name = f"``🎺쿠크(노말) 1관문``", value = f"``골드 : 500골드`` \n ``보상 : 나팔 1개`` \n ``더보기 : 나팔 1개``", inline = True)
            embed_5.add_field(name = f"``🎺쿠크(노말) 2관문``", value = f"``골드 : 1000골드`` \n ``보상 : 나팔 2개`` \n ``더보기 : 나팔 2개``", inline = True)
            embed_5.add_field(name = f"``🎺쿠크(노말) 3관문``", value = f"``골드 : 3000골드`` \n ``보상 : 나팔 2개`` \n ``더보기 : 나팔 2개``", inline = True)
            await ctx.reply(embed = embed_5)
        elif 군단장 == '아브렐슈드 노말' or 군단장 == '아브 노말':
            embed_6 = discord.Embed(color = 0x2F3136)
            embed_6.add_field(name = f"``🔯아브(노말) 1~2관문``", value = f"``골드 : 4500골드`` \n ``보상 : 뿔 7개`` \n ``더보기 : 뿔 7개``", inline = True)
            embed_6.add_field(name = f"``🔯아브(노말) 3~4관문``", value = f"``골드 : 1500골드`` \n ``보상 : 뿔 7개`` \n ``더보기 : 뿔 7개``", inline = True)
            embed_6.add_field(name = f"``🔯아브(노말) 5~6관문``", value = f"``골드 : 1500골드`` \n ``보상 : 뿔 8개`` \n ``더보기 : 뿔 8개``", inline = True)
            await ctx.reply(embed = embed_6)
        elif 군단장 == '아브렐슈드 하드' or 군단장 == '아브 하드':
            embed_7 = discord.Embed(color = 0x2F3136)
            embed_7.add_field(name = f"``🔯아브(하드) 1~2관문``", value = f"``골드 : 5500골드`` \n ``보상 : 사념 7개`` \n ``더보기 : 사념 7개``", inline = True)
            embed_7.add_field(name = f"``🔯아브(하드) 3~4관문``", value = f"``골드 : 2000골드`` \n ``보상 : 사념 7개`` \n ``더보기 : 사념 7개``", inline = True)
            embed_7.add_field(name = f"``🔯아브(하드) 5~6관문``", value = f"``골드 : 2000골드`` \n ``보상 : 사념 8개`` \n ``더보기 : 사념 8개``", inline = True)
            await ctx.reply(embed = embed_7)
        else:
            await ctx.reply(content = '``🌷군단장 정보를 찾을 수 없습니다. 다시 입력 해주세요.``')
    else:
        await ctx.reply(content = '``🌷해당 명령어는 이 채널에서 작동하지 않거나, 명령어 채널을 설정해 주셔야 합니다.``')


# random.choices with weights         
@Slash.slash(name="품질", description="공개된 확률에 따라 품질 업그레이드를 진행해 볼 수 있습니다.")
async def commandData(ctx: SlashContext):
    await ctx.defer(hidden = True)
    with open('command_channel.bin', 'rb') as f:
        command_channel = pickle.load(f)
    if ctx.channel.id in command_channel:
        if os.path.isfile(f'userData/{ctx.author.id}.bin') is True:
            with open(f'userData/{ctx.author.id}.bin', 'rb') as f:
                userData = pickle.load(f)
            components = [
            create_button(label = "업그레이드", style = 1, custom_id = 'commandUser_n'),
            create_button(label = "자랑하기", style = 3, custom_id = 'commandData'),
            create_button(label = "초기화", style = 4, custom_id = 'commandData_n')
            ]
            row = create_actionrow(*components)
            await ctx.reply(content = f"``🌷{ctx.author.name}님의 현재 품질은 {userData['num']} 입니다.``", components = [row])
        else:
            components_new = [
            create_button(label = "시작하기", style = 1, custom_id = 'commandUser')
            ]
            row_new = create_actionrow(*components_new)
            await ctx.reply(content = f"``🌷{ctx.author.name}님, 품질 업그레이드를 하시려면 아래의 버튼을 눌러주세요.``", components = [row_new])
    else:
        await ctx.reply(content = '``🌷해당 명령어는 이 채널에서 작동하지 않거나, 명령어 채널을 설정해 주셔야 합니다.``')        
        
@Slash.component_callback()
async def commandUser(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    z = random.choices(
        [m.a, m.a_1, m.a_2, m.a_3, m.a_4, m.a_5, m.a_6, m.a_7, m.a_8, m.a_9], 
        weights=[25.19, 21.41, 17.63, 13.86, 10.07, 6.30, 2.52, 1.26, 1.00, 0.76]
        )
    z_1 = random.choice(random.choice(z))
    userData = {'f_count' : 0, 'count' : 0, 'num' : z_1}
    try:
        with open(f'userData/{ctx.author.id}.bin', 'wb') as f:
            pickle.dump(userData, f)
        components = [
        create_button(label = "업그레이드", style = 1, custom_id = 'commandUser_n'),
        create_button(label = "자랑하기", style = 3, custom_id = 'commandData'),
        create_button(label = "초기화", style = 4, custom_id = 'commandData_n')
        ]
        row = create_actionrow(*components)
        await ctx.edit_origin(content = f"``🌷{ctx.author.name}님의 현재 품질 : {z_1} ``", components = [row])
    except:
        await ctx.reply(content = f"``🌷{ctx.author.name}님의 데이터가 없습니다.``")

@Slash.component_callback()
async def commandData(ctx: ComponentContext):
    await ctx.defer(hidden=False)
    try:
        with open(f'userData/{ctx.author.id}.bin', 'rb') as f:
            userData = pickle.load(f)
        await ctx.reply(content = f"``🌷{ctx.author.name}님이 품질 {userData['num']}을 {userData['count']}번 시도하여 달성하셨습니다. 모두 축하해 주세요!``")
    except:
        await ctx.reply(content = f"``🌷{ctx.author.name}님의 데이터가 없습니다.``")

@Slash.component_callback()
async def commandUser_n(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    components = [
    create_button(label = "1회", style = 1, custom_id = 'commandSelect_m'),
    create_button(label = "100회", style = 1, custom_id = 'commandSelect_mm'),
    create_button(label = "1000회", style = 1, custom_id = 'commandSelect_mmm')
    ]
    row = create_actionrow(*components)
    await ctx.edit_origin(content = f"``🌷{ctx.author.name}님, 시행 횟수를 선택 해 주세요.``", components = [row])        
        
@Slash.component_callback()
async def commandSelect_m(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    z = random.choices(
        [m.a, m.a_1, m.a_2, m.a_3, m.a_4, m.a_5, m.a_6, m.a_7, m.a_8, m.a_9], 
        weights=[25.19, 21.41, 17.63, 13.86, 10.07, 6.30, 2.52, 1.26, 1.00, 0.76]
        )
    z_1 = random.choice(random.choice(z))
    try:
        with open(f'userData/{ctx.author.id}.bin', 'rb') as f:
            userData = pickle.load(f)
        if userData['num'] == 100:
            components = [
            create_button(label = "자랑하기", style = 3, custom_id = 'commandData'),
            create_button(label = "초기화", style = 4, custom_id = 'commandData_n')
            ]
            row_m = create_actionrow(*components)
            await ctx.edit_origin(content = '``🌷현재 품질이 이미 최고 단계 입니다.``', components = [row_m])
        if userData['num'] < z_1:
            userData['count'] = userData['count'] + 1
            components = [
            create_button(label = "업그레이드", style = 1, custom_id = 'commandUser_n'),
            create_button(label = "자랑하기", style = 3, custom_id = 'commandData'),
            create_button(label = "초기화", style = 4, custom_id = 'commandData_n')
            ]
            row = create_actionrow(*components)
            await ctx.edit_origin(content = f'``🌷업그레이드 성공! 품질 {userData["num"]} -> {z_1}``', components = [row])
            data_a = {'f_count' : 0, 'count' : userData['count'], 'num' : z_1}
            with open(f'userData/{ctx.author.id}.bin', 'wb') as f: 
                pickle.dump(data_a, f)
        else:
            with open(f'userData/{ctx.author.id}.bin', 'rb') as f:
                userData_e = pickle.load(f)
            userData_e['f_count'] = userData_e['f_count'] + 1
            userData_e['count'] = userData_e['count'] + 1
            components_new = [
            create_button(label = "업그레이드", style = 1, custom_id = 'commandUser_n'),
            create_button(label = "자랑하기", style = 3, custom_id = 'commandData'),
            create_button(label = "초기화", style = 4, custom_id = 'commandData_n')
            ]
            row_new = create_actionrow(*components_new)
            await ctx.edit_origin(content = f'``🌷업그레이드 실패({userData_e["f_count"]}회) 현재 품질 -> {userData_e["num"]}``', components = [row_new])
            with open(f'userData/{ctx.author.id}.bin', 'wb') as f: 
                pickle.dump(userData_e, f)
    except:
        pass

@Slash.component_callback()
async def commandSelect_mm(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    with open(f'userData/{ctx.author.id}.bin', 'rb') as f:
        userData = pickle.load(f)
    if userData['num'] == 100:
        components = [
        create_button(label = "자랑하기", style = 3, custom_id = 'commandData'),
        create_button(label = "초기화", style = 4, custom_id = 'commandData_n')
        ]
        row_m = create_actionrow(*components)
        await ctx.edit_origin(content = '``🌷현재 품질이 이미 최고 단계 입니다.``', components = [row_m])
    try:
        n = 0
        while n <= 100:
            n = n + 1
            z = random.choices(
                [m.a, m.a_1, m.a_2, m.a_3, m.a_4, m.a_5, m.a_6, m.a_7, m.a_8, m.a_9], 
                weights=[25.19, 21.41, 17.63, 13.86, 10.07, 6.30, 2.52, 1.26, 1.00, 0.76]
                )
            z_1 = random.choice(random.choice(z))
            if userData['num'] < z_1:
                components = [
                create_button(label = "업그레이드", style = 1, custom_id = 'commandUser_n'),
                create_button(label = "자랑하기", style = 3, custom_id = 'commandData'),
                create_button(label = "초기화", style = 4, custom_id = 'commandData_n')
                ]
                row = create_actionrow(*components)
                await ctx.edit_origin(content = f'``🌷업그레이드 성공!({n}회) 품질 {userData["num"]} -> {z_1}``', components = [row])
                userData_a = {'f_count' : 0, 'count' : userData["count"] + n, 'num' : z_1}
                with open(f'userData/{ctx.author.id}.bin', 'wb') as f: 
                    pickle.dump(userData_a, f)
                break
        if n == 101:
            components_new = [
            create_button(label = "업그레이드", style = 1, custom_id = 'commandUser_n'),
            create_button(label = "자랑하기", style = 3, custom_id = 'commandData'),
            create_button(label = "초기화", style = 4, custom_id = 'commandData_n')
            ]
            row_new = create_actionrow(*components_new)
            await ctx.edit_origin(content = f'``🌷업그레이드 실패({userData["f_count"] + n-1}회) 현재 품질 -> {userData["num"]}``', components = [row_new])
            userData_e = {'f_count' : userData['f_count'] + n-1, 'count' : userData['count'] + n-1, 'num': userData["num"]}
            with open(f'userData/{ctx.author.id}.bin', 'wb') as f: 
                pickle.dump(userData_e, f)
    except:
        pass

@Slash.component_callback()
async def commandSelect_mmm(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    with open(f'userData/{ctx.author.id}.bin', 'rb') as f:
        userData = pickle.load(f)
    if userData['num'] == 100:
        components = [
        create_button(label = "자랑하기", style = 3, custom_id = 'commandData'),
        create_button(label = "초기화", style = 4, custom_id = 'commandData_n')
        ]
        row_m = create_actionrow(*components)
        await ctx.edit_origin(content = '``🌷현재 품질이 이미 최고 단계 입니다.``', components = [row_m])
    try:
        n = 0
        while n <= 1000:
            n = n + 1
            z = random.choices(
                [m.a, m.a_1, m.a_2, m.a_3, m.a_4, m.a_5, m.a_6, m.a_7, m.a_8, m.a_9], 
                weights=[25.19, 21.41, 17.63, 13.86, 10.07, 6.30, 2.52, 1.26, 1.00, 0.76]
                )
            z_1 = random.choice(random.choice(z))
            if userData['num'] < z_1:
                components = [
                create_button(label = "업그레이드", style = 1, custom_id = 'commandUser_n'),
                create_button(label = "자랑하기", style = 3, custom_id = 'commandData'),
                create_button(label = "초기화", style = 4, custom_id = 'commandData_n')
                ]
                row = create_actionrow(*components)
                await ctx.edit_origin(content = f'``🌷업그레이드 성공!({n}회) 품질 {userData["num"]} -> {z_1}``', components = [row])
                userData_a = {'f_count' : 0, 'count' : userData["count"] + n, 'num' : z_1}
                with open(f'userData/{ctx.author.id}.bin', 'wb') as f: 
                    pickle.dump(userData_a, f)
                break
        if n == 1001:
            components_new = [
            create_button(label = "업그레이드", style = 1, custom_id = 'commandUser_n'),
            create_button(label = "자랑하기", style = 3, custom_id = 'commandData'),
            create_button(label = "초기화", style = 4, custom_id = 'commandData_n')
            ]
            row_new = create_actionrow(*components_new)
            await ctx.edit_origin(content = f'``🌷업그레이드 실패({userData["f_count"] + n-1}회) 현재 품질 -> {userData["num"]}``', components = [row_new])
            userData_e = {'f_count' : userData['f_count'] + n-1, 'count' : userData['count'] + n-1, 'num': userData["num"]}
            with open(f'userData/{ctx.author.id}.bin', 'wb') as f: 
                pickle.dump(userData_e, f)
    except:
        pass

@Slash.component_callback()
async def commandData_n(ctx: ComponentContext):
    await ctx.defer(edit_origin = True)
    try:
        os.remove(f'userData/{ctx.author.id}.bin')
        components = [
        create_button(label = "시작하기", style = 1, custom_id = 'commandUser')
        ]
        row = create_actionrow(*components)
        await ctx.edit_origin(content = f'``🌷{ctx.author.name}님, 품질 초기화가 완료되었습니다.``', components = [row])
    except:
        await ctx.reply(content = f"``🌷{ctx.author.name}님의 데이터가 없습니다.``")  
  

# random select number 
@Slash.slash(name="주사위", description="츄니가 주사위를 던져서 결과를 알려드립니다.")
async def random_select(ctx: SlashContext):
    await ctx.defer(hidden = False)
    num = random.randrange(1,8)
    if num == 7:
        m = await ctx.reply('``🌷주사위를 던져 숫자 7이(가) 나왔습니다.``')
        await asyncio.sleep(3)
        await m.edit(content = '``🌷헤헷...``')
    else:
        await ctx.reply('``🌷주사위를 던져 숫자 {}이(가) 나왔습니다.``'.format(num)) 


@Slash.slash(name="등록", description="원정대에 있는 캐릭터의 닉네임을 이용해 모든 캐릭터를 등록합니다.", guild_ids = [885816410616520746])
async def test(ctx: SlashContext, 캐릭터명):
    await ctx.defer(hidden = True)
    try:
        user = requests.get(f'https://lostark.game.onstove.com/Profile/Character/{캐릭터명}')
        soup = BeautifulSoup(user.text, 'lxml')
        user_Data = soup.find_all('ul', 'profile-character-list__char')
        userName = re.findall(r'<span>(.+?)</span>', str(user_Data))
    except:
        await ctx.reply('``🌷캐릭터를 찾을 수 없습니다.``')
    
    if os.path.isdir(f'{ctx.author.id}') is True:
        pass
    else:
        os.makedirs(f'{ctx.author.id}')
    for name in userName:
        try:
            userData = {
                '캐릭터명' : f'{name}',
                '가디언 토벌' : '기록 없음',
                '카오스 던전' : '기록 없음',
                '발탄' : '기록 없음',
                '비아키스' : '기록 없음',
                '쿠크세이튼' : '기록 없음',
                '아브렐슈드' : '기록 없음',
                '아르고스' : '기록 없음',
                '도전 어비스 던전' : '기록 없음',
                '도전 가디언 토벌' : '기록 없음'
                }
            with open(f'{ctx.author.id}/{name}.bin', 'wb') as f:
                pickle.dump(userData, f)
            with open(f'{ctx.author.id}/980113.bin', 'wb') as f:
                pickle.dump(f)
        except:
            continue
    await ctx.reply(content = '``🌷원정대 등록이 완료되었습니다. 잘못 등록하셨을 경우, 삭제 명령어를 이용해주세요.``')


@Slash.slash(name="삭제", description="등록된 원정대의 모든 캐릭터를 삭제합니다.", guild_ids = [885816410616520746])
async def test_1234124(ctx: SlashContext):
    await ctx.defer(hidden = True)
    try:
        dir = f'{ctx.author.id}'
        dirName = os.listdir(dir)
        for item in dirName:
            if item.endswith('.bin'):
                os.remove(os.path.join(dir, item))
        await ctx.reply(content = '``🌷등록된 원정대가 정상적으로 삭제 되었습니다.``')
    except:
        await ctx.reply(content = '``🌷오류가 발생하였습니다. 등록이 되지 않은 원정대 입니다.``')


@Slash.slash(name="컨텐츠", description="등록된 원정대의 모든 캐릭터의 컨텐츠를 관리 할 수 있습니다.", guild_ids = [885816410616520746])
async def test_test(ctx: SlashContext):
    await ctx.defer(hidden = True)
    try:
        userDataList = os.listdir(f'{ctx.author.id}')
        userDataList.remove('980113.bin')
        select = create_select(
            options = [
                create_select_option("defult", value = "defult")
                ], 
                placeholder="캐릭터를 선택하세요.",
                custom_id = 'check_user'
                )
        for n in userDataList:
            try:
                select['options'].append((create_select_option(f"{n[:-4]}", value = f"{n[:-4]}", description = f'등록된 캐릭터 입니다.')))
            except:
                continue
        del select['options'][0]
        row = create_actionrow(select)
        await ctx.reply(content = '``🌷캐릭터를 선택 해주세요.``', components = [row])
    except:
        await ctx.reply('``🌷등록되지 않은 원정대 입니다. 이용하시려면 등록 명령어로 등록을 진행 해주세요.``')


@Slash.component_callback()
async def check_user(ctx: SlashContext):
    await ctx.defer(edit_origin = True)
    resource = requests.get(f'https://lostark.game.onstove.com/Profile/Character/{ctx.selected_options[0]}')
    source = resource.text
    soup = BeautifulSoup(source, 'lxml')
    components = [
        create_button(label= '일일', style = 3, custom_id = 'user_date'),
        create_button(label = '주간', style = 1, custom_id = 'user_week'),
        create_button(label = '변경', style = 2, custom_id = 'user_change'),
        create_button(label = '초기화', style = 4, custom_id = 'user_reset')
        ]
    row = create_actionrow(*components)
    with open(f'{ctx.author.id}/{ctx.selected_options[0]}.bin', 'rb') as f:
        userData = pickle.load(f)
    embed = discord.Embed(color = 0x2F3136)
    embed.add_field(name = f"> ``🌷{ctx.selected_options[0]}``", value = f"> ``{soup.find('img', class_ = 'profile-character-info__img').attrs['alt']}``", inline = True)
    embed.add_field(name = f"> ``📕가디언 토벌``", value = f"> ``{userData['가디언 토벌']}``", inline = True)
    embed.add_field(name = f"> ``📕카오스 던전``", value = f"> ``{userData['카오스 던전']}``", inline = True)
    embed.add_field(name = f"``🔯발탄``", value = f"``{userData['발탄']}``", inline = True)
    embed.add_field(name = f"``🔯비아키스``", value = f"``{userData['비아키스']}``", inline = True)
    embed.add_field(name = f"``🔯쿠크세이튼``", value = f"``{userData['쿠크세이튼']}``", inline = True)
    embed.add_field(name = f"``🔯아브렐슈드``", value = f"``{userData['아브렐슈드']}``", inline = True)
    embed.add_field(name = f"``🔯아르고스``", value = f"``{userData['아르고스']}``", inline = True)
    embed.add_field(name = f"⠀", value = f"⠀", inline = True)
    embed.add_field(name = f"``👑도전 어비스 던전``", value = f"``{userData['도전 어비스 던전']}``", inline = True)
    embed.add_field(name = f"``👑도전 가디언 토벌``", value = f"``{userData['도전 가디언 토벌']}``", inline = True)
    await ctx.edit_origin(content = '``🌷해당 캐릭터의 컨텐츠 진행 정보입니다.``', embed = embed, components = [row])
    useropen = {
        '마지막으로 저장된 캐릭터' : f'{ctx.selected_options[0]}'
        }
    with open(f'{ctx.author.id}/980113.bin', 'wb') as f:
        pickle.dump(useropen, f)


@Slash.component_callback()
async def user_change(ctx: SlashContext):
    await ctx.defer(edit_origin = True)
    try:
        userDataList = os.listdir(f'{ctx.author.id}')
        userDataList.remove('980113.bin')
        select = create_select(
            options = [
                create_select_option("defult", value = "defult")
                ], 
                placeholder="캐릭터를 선택하세요.",
                custom_id = 'check_user'
                )
        for n in userDataList:
            try:
                select['options'].append((create_select_option(f"{n[:-4]}", value = f"{n[:-4]}", description = f'등록된 캐릭터 입니다.')))
            except:
                continue
        del select['options'][0]
        row = create_actionrow(select)
        await ctx.edit_origin(content = '``🌷변경을 원하는 캐릭터를 선택 해주세요.``', components = [row])
    except:
        await ctx.edit_origin(content = '``🌷오류가 발생하였습니다.``')


@Slash.component_callback()
async def user_reset(ctx: SlashContext):
    await ctx.defer(edit_origin = True)
    try:
        userDataList = os.listdir(f'{ctx.author.id}')
        userDataList.remove('980113.bin')
        select = create_select(
            options = [
                create_select_option("defult", value = "defult")
                ], 
                placeholder = "초기화 할 캐릭터를 선택하세요.",
                min_values = 1,
                custom_id = 'user_selectDel'
                )
        for n in userDataList:
            try:
                select['options'].append((create_select_option(f"{n[:-4]}", value = f"{n[:-4]}", description = f'등록된 캐릭터 입니다.')))
            except:
                continue
        del select['options'][0]
        row = create_actionrow(select)
        await ctx.edit_origin(content = '``🌷초기화를 원하는 캐릭터를 선택 해주세요.``', components = [row])
    except:
        await ctx.edit_origin(content = '``🌷오류가 발생하였습니다.``')


@Slash.component_callback()
async def user_selectDel(ctx: SlashContext):
    await ctx.defer(edit_origin = True)
    try:
        components = [
            create_button(label= '일일', style = 4, custom_id = 'del_date'),
            create_button(label = '주간', style = 4, custom_id = 'del_week'),
            create_button(label = '모두', style = 4, custom_id = 'del_all'),
            create_button(label = '취소', style = 4, custom_id = 'del_cancle')
            ]
        row = create_actionrow(*components)
        useropen = {
            '마지막으로 저장된 캐릭터' : f'{ctx.selected_options[0]}'
            }
        with open(f'{ctx.author.id}/980113.bin', 'wb') as f:
            pickle.dump(useropen, f)
        await ctx.edit_origin(content = '``🌷초기화를 원하시는 컨텐츠를 선택 해주세요.``', components = [row])
    except:
        await ctx.edit_origin(content = '``🌷오류가 발생하였습니다.``')


@Slash.component_callback()
async def del_cancle(ctx: SlashContext):
    await ctx.defer(edit_origin = True)
    components = [
        create_button(label= '일일', style = 3, custom_id = 'user_date'),
        create_button(label = '주간', style = 1, custom_id = 'user_week'),
        create_button(label = '변경', style = 2, custom_id = 'user_change'),
        create_button(label = '초기화', style = 4, custom_id = 'user_reset')
        ]
    row = create_actionrow(*components)
    await ctx.edit_origin(content = '``🌷해당 캐릭터의 컨텐츠 초기화를 취소 하였습니다.``', components = [row])


@Slash.component_callback()
async def del_week(ctx: SlashContext):
    await ctx.defer(edit_origin = True)
    with open(f'{ctx.author.id}/980113.bin', 'rb') as f:
        user = pickle.load(f)
    resource = requests.get(f'https://lostark.game.onstove.com/Profile/Character/{user["마지막으로 저장된 캐릭터"]}')
    source = resource.text
    soup = BeautifulSoup(source, 'lxml')
    with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'rb') as f:
        userData_change = pickle.load(f)
    userData_change['발탄'] = '기록 없음'
    userData_change['비아키스'] = '기록 없음'
    userData_change['쿠크세이튼'] = '기록 없음'
    userData_change['아브렐슈드'] = '기록 없음'
    userData_change['아르고스'] = '기록 없음'
    userData_change['도전 어비스 던전'] = '기록 없음'
    userData_change['도전 가디언 토벌'] = '기록 없음'
    try:
        with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'wb') as f:
            pickle.dump(userData_change, f)
        with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'rb') as f:
            userData = pickle.load(f)
        components = [
        create_button(label= '일일', style = 3, custom_id = 'user_date'),
        create_button(label = '주간', style = 1, custom_id = 'user_week'),
        create_button(label = '변경', style = 2, custom_id = 'user_change'),
        create_button(label = '초기화', style = 4, custom_id = 'user_reset')
        ]
        row = create_actionrow(*components)
        embed = discord.Embed(color = 0x2F3136)
        embed.add_field(name = f"> ``🌷{user['마지막으로 저장된 캐릭터']}``", value = f"> ``{soup.find('img', class_ = 'profile-character-info__img').attrs['alt']}``", inline = True)
        embed.add_field(name = f"> ``📕가디언 토벌``", value = f"> ``{userData['가디언 토벌']}``", inline = True)
        embed.add_field(name = f"> ``📕카오스 던전``", value = f"> ``{userData['카오스 던전']}``", inline = True)
        embed.add_field(name = f"``🔯발탄``", value = f"``{userData['발탄']}``", inline = True)
        embed.add_field(name = f"``🔯비아키스``", value = f"``{userData['비아키스']}``", inline = True)
        embed.add_field(name = f"``🔯쿠크세이튼``", value = f"``{userData['쿠크세이튼']}``", inline = True)
        embed.add_field(name = f"``🔯아브렐슈드``", value = f"``{userData['아브렐슈드']}``", inline = True)
        embed.add_field(name = f"``🔯아르고스``", value = f"``{userData['아르고스']}``", inline = True)
        embed.add_field(name = f"⠀", value = f"⠀", inline = True)
        embed.add_field(name = f"``👑도전 어비스 던전``", value = f"``{userData['도전 어비스 던전']}``", inline = True)
        embed.add_field(name = f"``👑도전 가디언 토벌``", value = f"``{userData['도전 가디언 토벌']}``", inline = True)
        await ctx.edit_origin(content = '``🌷해당 캐릭터의 컨텐츠 전체 초기화가 완료되었습니다.``', embed = embed, components = [row])
    except:
        await ctx.edit_origin(content = '``🌷오류가 발생하였습니다.``')


@Slash.component_callback()
async def del_date(ctx: SlashContext):
    await ctx.defer(edit_origin = True)
    with open(f'{ctx.author.id}/980113.bin', 'rb') as f:
        user = pickle.load(f)
    resource = requests.get(f'https://lostark.game.onstove.com/Profile/Character/{user["마지막으로 저장된 캐릭터"]}')
    source = resource.text
    soup = BeautifulSoup(source, 'lxml')
    with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'rb') as f:
        userData_change = pickle.load(f)
    userData_change['가디언 토벌'] = '진행 가능'
    userData_change['카오스 던전'] = '진행 가능'
    try:
        with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'wb') as f:
            pickle.dump(userData_change, f)
        with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'rb') as f:
            userData = pickle.load(f)
        components = [
        create_button(label= '일일', style = 3, custom_id = 'user_date'),
        create_button(label = '주간', style = 1, custom_id = 'user_week'),
        create_button(label = '변경', style = 2, custom_id = 'user_change'),
        create_button(label = '초기화', style = 4, custom_id = 'user_reset')
        ]
        row = create_actionrow(*components)
        embed = discord.Embed(color = 0x2F3136)
        embed.add_field(name = f"> ``🌷{user['마지막으로 저장된 캐릭터']}``", value = f"> ``{soup.find('img', class_ = 'profile-character-info__img').attrs['alt']}``", inline = True)
        embed.add_field(name = f"> ``📕가디언 토벌``", value = f"> ``{userData['가디언 토벌']}``", inline = True)
        embed.add_field(name = f"> ``📕카오스 던전``", value = f"> ``{userData['카오스 던전']}``", inline = True)
        embed.add_field(name = f"``🔯발탄``", value = f"``{userData['발탄']}``", inline = True)
        embed.add_field(name = f"``🔯비아키스``", value = f"``{userData['비아키스']}``", inline = True)
        embed.add_field(name = f"``🔯쿠크세이튼``", value = f"``{userData['쿠크세이튼']}``", inline = True)
        embed.add_field(name = f"``🔯아브렐슈드``", value = f"``{userData['아브렐슈드']}``", inline = True)
        embed.add_field(name = f"``🔯아르고스``", value = f"``{userData['아르고스']}``", inline = True)
        embed.add_field(name = f"⠀", value = f"⠀", inline = True)
        embed.add_field(name = f"``👑도전 어비스 던전``", value = f"``{userData['도전 어비스 던전']}``", inline = True)
        embed.add_field(name = f"``👑도전 가디언 토벌``", value = f"``{userData['도전 가디언 토벌']}``", inline = True)
        await ctx.edit_origin(content = '``🌷해당 캐릭터의 일일 컨텐츠 초기화가 완료되었습니다.``', embed = embed, components = [row])
    except:
        await ctx.edit_origin(content = '``🌷오류가 발생하였습니다.``')


@Slash.component_callback()
async def del_all(ctx: SlashContext):
    await ctx.defer(edit_origin = True)
    with open(f'{ctx.author.id}/980113.bin', 'rb') as f:
        user = pickle.load(f)
    resource = requests.get(f'https://lostark.game.onstove.com/Profile/Character/{user["마지막으로 저장된 캐릭터"]}')
    source = resource.text
    soup = BeautifulSoup(source, 'lxml')
    userData = {
                '캐릭터명' : f'{user["마지막으로 저장된 캐릭터"]}',
                '가디언 토벌' : '진행 가능',
                '카오스 던전' : '진행 가능',
                '발탄' : '0관문',
                '비아키스' : '0관문',
                '쿠크세이튼' : '0관문',
                '아브렐슈드' : '0관문',
                '아르고스' : '0관문',
                '도전 어비스 던전' : '진행 가능',
                '도전 가디언 토벌' : '진행 가능'
                }
    try:
        with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'wb') as f:
            pickle.dump(userData, f)
        with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'rb') as f:
            userData = pickle.load(f)
        components = [
        create_button(label= '일일', style = 3, custom_id = 'user_date'),
        create_button(label = '주간', style = 1, custom_id = 'user_week'),
        create_button(label = '변경', style = 2, custom_id = 'user_change'),
        create_button(label = '초기화', style = 4, custom_id = 'user_reset')
        ]
        row = create_actionrow(*components)
        embed = discord.Embed(color = 0x2F3136)
        embed.add_field(name = f"> ``🌷{user['마지막으로 저장된 캐릭터']}``", value = f"> ``{soup.find('img', class_ = 'profile-character-info__img').attrs['alt']}``", inline = True)
        embed.add_field(name = f"> ``📕가디언 토벌``", value = f"> ``{userData['가디언 토벌']}``", inline = True)
        embed.add_field(name = f"> ``📕카오스 던전``", value = f"> ``{userData['카오스 던전']}``", inline = True)
        embed.add_field(name = f"``🔯발탄``", value = f"``{userData['발탄']}``", inline = True)
        embed.add_field(name = f"``🔯비아키스``", value = f"``{userData['비아키스']}``", inline = True)
        embed.add_field(name = f"``🔯쿠크세이튼``", value = f"``{userData['쿠크세이튼']}``", inline = True)
        embed.add_field(name = f"``🔯아브렐슈드``", value = f"``{userData['아브렐슈드']}``", inline = True)
        embed.add_field(name = f"``🔯아르고스``", value = f"``{userData['아르고스']}``", inline = True)
        embed.add_field(name = f"⠀", value = f"⠀", inline = True)
        embed.add_field(name = f"``👑도전 어비스 던전``", value = f"``{userData['도전 어비스 던전']}``", inline = True)
        embed.add_field(name = f"``👑도전 가디언 토벌``", value = f"``{userData['도전 가디언 토벌']}``", inline = True)
        await ctx.edit_origin(content = '``🌷해당 캐릭터의 컨텐츠 전체 초기화가 완료되었습니다.``', embed = embed, components = [row])
    except:
        await ctx.edit_origin(content = '``🌷오류가 발생하였습니다.``')


@Slash.component_callback()
async def user_date(ctx: SlashContext):
    await ctx.defer(edit_origin = True)
    components = [
        create_button(label= '가디언 토벌', style = 3, custom_id = 'user_date_1'),
        create_button(label = '카오스 던전', style = 3, custom_id = 'user_date_2'),
        create_button(label = '취소', style = 2, custom_id = 'user_back')
        ]
    row = create_actionrow(*components)
    await ctx.edit_origin(content = '``🌷완료한 일일 컨텐츠를 선택 해주세요.``', components = [row])


@Slash.component_callback()
async def user_back(ctx: SlashContext):
    await ctx.defer(edit_origin = True)
    components = [
        create_button(label= '일일', style = 3, custom_id = 'user_date'),
        create_button(label = '주간', style = 1, custom_id = 'user_week'),
        create_button(label = '변경', style = 2, custom_id = 'user_change'),
        create_button(label = '초기화', style = 4, custom_id = 'user_reset')
        ]
    row = create_actionrow(*components)
    await ctx.edit_origin(content = '``🌷선택을 취소했습니다.``', components = [row])


@Slash.component_callback()
async def user_date_1(ctx: SlashContext):
    await ctx.defer(edit_origin = True)
    with open(f'{ctx.author.id}/980113.bin', 'rb') as f:
        user = pickle.load(f)
    resource = requests.get(f'https://lostark.game.onstove.com/Profile/Character/{user["마지막으로 저장된 캐릭터"]}')
    source = resource.text
    soup = BeautifulSoup(source, 'lxml')
    components = [
        create_button(label= '일일', style = 3, custom_id = 'user_date'),
        create_button(label = '주간', style = 1, custom_id = 'user_week'),
        create_button(label = '변경', style = 2, custom_id = 'user_change'),
        create_button(label = '초기화', style = 4, custom_id = 'user_reset')
        ]
    row = create_actionrow(*components)
    with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'rb') as f:
        userData = pickle.load(f)
    userData['가디언 토벌'] = '완료'
    with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'wb') as f:
        pickle.dump(userData, f)
    embed = discord.Embed(color = 0x2F3136)
    embed.add_field(name = f"> ``🌷{user['마지막으로 저장된 캐릭터']}``", value = f"> ``{soup.find('img', class_ = 'profile-character-info__img').attrs['alt']}``", inline = True)
    embed.add_field(name = f"> ``📕가디언 토벌``", value = f"> ``{userData['가디언 토벌']}``", inline = True)
    embed.add_field(name = f"> ``📕카오스 던전``", value = f"> ``{userData['카오스 던전']}``", inline = True)
    embed.add_field(name = f"``🔯발탄``", value = f"``{userData['발탄']}``", inline = True)
    embed.add_field(name = f"``🔯비아키스``", value = f"``{userData['비아키스']}``", inline = True)
    embed.add_field(name = f"``🔯쿠크세이튼``", value = f"``{userData['쿠크세이튼']}``", inline = True)
    embed.add_field(name = f"``🔯아브렐슈드``", value = f"``{userData['아브렐슈드']}``", inline = True)
    embed.add_field(name = f"``🔯아르고스``", value = f"``{userData['아르고스']}``", inline = True)
    embed.add_field(name = f"⠀", value = f"⠀", inline = True)
    embed.add_field(name = f"``👑도전 어비스 던전``", value = f"``{userData['도전 어비스 던전']}``", inline = True)
    embed.add_field(name = f"``👑도전 가디언 토벌``", value = f"``{userData['도전 가디언 토벌']}``", inline = True)
    await ctx.edit_origin(content = '``🌷해당 캐릭터의 컨텐츠 진행 정보입니다.``', embed = embed, components = [row])


@Slash.component_callback()
async def user_date_2(ctx: SlashContext):
    await ctx.defer(edit_origin = True)
    with open(f'{ctx.author.id}/980113.bin', 'rb') as f:
        user = pickle.load(f)
    resource = requests.get(f'https://lostark.game.onstove.com/Profile/Character/{user["마지막으로 저장된 캐릭터"]}')
    source = resource.text
    soup = BeautifulSoup(source, 'lxml')
    components = [
        create_button(label= '일일', style = 3, custom_id = 'user_date'),
        create_button(label = '주간', style = 1, custom_id = 'user_week'),
        create_button(label = '변경', style = 2, custom_id = 'user_change'),
        create_button(label = '초기화', style = 4, custom_id = 'user_reset')
        ]
    row = create_actionrow(*components)
    with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'rb') as f:
        userData = pickle.load(f)
    userData['카오스 던전'] = '완료'
    with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'wb') as f:
        pickle.dump(userData, f)
    embed = discord.Embed(color = 0x2F3136)
    embed.add_field(name = f"> ``🌷{user['마지막으로 저장된 캐릭터']}``", value = f"> ``{soup.find('img', class_ = 'profile-character-info__img').attrs['alt']}``", inline = True)
    embed.add_field(name = f"> ``📕가디언 토벌``", value = f"> ``{userData['가디언 토벌']}``", inline = True)
    embed.add_field(name = f"> ``📕카오스 던전``", value = f"> ``{userData['카오스 던전']}``", inline = True)
    embed.add_field(name = f"``🔯발탄``", value = f"``{userData['발탄']}``", inline = True)
    embed.add_field(name = f"``🔯비아키스``", value = f"``{userData['비아키스']}``", inline = True)
    embed.add_field(name = f"``🔯쿠크세이튼``", value = f"``{userData['쿠크세이튼']}``", inline = True)
    embed.add_field(name = f"``🔯아브렐슈드``", value = f"``{userData['아브렐슈드']}``", inline = True)
    embed.add_field(name = f"``🔯아르고스``", value = f"``{userData['아르고스']}``", inline = True)
    embed.add_field(name = f"⠀", value = f"⠀", inline = True)
    embed.add_field(name = f"``👑도전 어비스 던전``", value = f"``{userData['도전 어비스 던전']}``", inline = True)
    embed.add_field(name = f"``👑도전 가디언 토벌``", value = f"``{userData['도전 가디언 토벌']}``", inline = True)
    await ctx.edit_origin(content = '``🌷해당 캐릭터의 컨텐츠 진행 정보입니다.``', embed = embed, components = [row])


@Slash.component_callback()
async def user_week(ctx: SlashContext):
    await ctx.defer(edit_origin = True)
    components = [
        create_button(label= '군단장 레이드', style = 1, custom_id = 'user_week_1'),
        create_button(label = '도전 레이드', style = 1, custom_id = 'user_week_2'),
        create_button(label = '취소', style = 2, custom_id = 'user_back')
        ]
    row = create_actionrow(*components)
    await ctx.edit_origin(content = '``🌷완료하신 주간 컨텐츠를 선택 해주세요.``', components = [row])


@Slash.component_callback()
async def user_week_1(ctx: SlashContext):
    await ctx.defer(edit_origin = True)
    select = create_select(
            options = [
                create_select_option("발탄", value = "발탄", description = '마수군단장 발탄'),
                create_select_option("비아키스", value = "비아키스", description = '욕망군단장 비아키스'),
                create_select_option("쿠크세이튼", value = "쿠크세이튼", description = '광기군단장 쿠크세이튼'),
                create_select_option("아브렐슈드", value = "아브렐슈드", description = '몽환군단장 아브렐슈드'),
                create_select_option("아르고스", value = "아르고스", description = '어비스 레이드 아르고스'),
                create_select_option("취소", value = "취소", description = '선택을 취소하고 뒤로 돌아가기')
                ], 
                placeholder="완료하신 컨텐츠를 선택 해주세요.",
                custom_id = 'check_week'
                )
    row = create_actionrow(select)
    await ctx.edit_origin(content = '``🌷완료하신 주간 컨텐츠를 선택 해주세요.``', components = [row])


@Slash.component_callback()
async def check_week(ctx: SlashContext):
    await ctx.defer(edit_origin = True)
    try:
        if ctx.selected_options[0] == '취소':
            components = [
            create_button(label= '군단장 레이드', style = 1, custom_id = 'user_week_1'),
            create_button(label = '도전 레이드', style = 1, custom_id = 'user_week_2'),
            create_button(label = '취소', style = 2, custom_id = 'user_back')
            ]
            row = create_actionrow(*components)
            await ctx.edit_origin(content = '``🌷선택을 취소했습니다.``', components = [row])
        else:
            if ctx.selected_options[0] == '발탄':
                select = create_select(
                options = [
                create_select_option("1관문 클리어", value = "1관문 클리어", description = '마수군단장 발탄 1관문 클리어'),
                create_select_option("2관문 클리어", value = "2관문 클리어", description = '마수군단장 발탄 2관문 클리어'),
                create_select_option("취소", value = "취소", description = '선택을 취소하고 뒤로 돌아가기')
                ], 
                placeholder="완료하신 관문을 선택 해주세요.",
                custom_id = 'check_commander_1'
                )
                row = create_actionrow(select)
                await ctx.edit_origin(content = '``🌷클리어하신 관문을 선택 해주세요.``', components = [row])
            elif ctx.selected_options[0] == '비아키스':
                select = create_select(
                options = [
                create_select_option("1관문 클리어", value = "1관문 클리어", description = '욕망군단장 비아키스 1관문 클리어'),
                create_select_option("2관문 클리어", value = "2관문 클리어", description = '욕망군단장 비아키스 2관문 클리어'),
                create_select_option("3관문 클리어", value = "3관문 클리어", description = '욕망군단장 비아키스 3관문 클리어'),
                create_select_option("취소", value = "취소", description = '선택을 취소하고 뒤로 돌아가기')
                ], 
                placeholder="완료하신 관문을 선택 해주세요.",
                custom_id = 'check_commander_2'
                )
                row = create_actionrow(select)
                await ctx.edit_origin(content = '``🌷클리어하신 관문을 선택 해주세요.``', components = [row])
            elif ctx.selected_options[0] == '쿠크세이튼':
                select = create_select(
                options = [
                create_select_option("1관문 클리어", value = "1관문 클리어", description = '광기군단장 쿠크세이튼 1관문 클리어'),
                create_select_option("2관문 클리어", value = "2관문 클리어", description = '광기군단장 쿠크세이튼 2관문 클리어'),
                create_select_option("3관문 클리어", value = "3관문 클리어", description = '광기군단장 쿠크세이튼 3관문 클리어'),
                create_select_option("취소", value = "취소", description = '선택을 취소하고 뒤로 돌아가기')
                ], 
                placeholder="완료하신 관문을 선택 해주세요.",
                custom_id = 'check_commander_3'
                )
                row = create_actionrow(select)
                await ctx.edit_origin(content = '``🌷클리어하신 관문을 선택 해주세요.``', components = [row])
            elif ctx.selected_options[0] == '아브렐슈드':
                select = create_select(
                options = [
                create_select_option("1~2관문 클리어", value = "1~2관문 클리어", description = '몽환군단장 아브렐슈드 1~2관문 클리어'),
                create_select_option("3~4관문 클리어", value = "3~4관문 클리어", description = '몽환군단장 아브렐슈드 3~4관문 클리어'),
                create_select_option("5~6관문 클리어", value = "5~6관문 클리어", description = '몽환군단장 아브렐슈드 5~6관문 클리어'),
                create_select_option("취소", value = "취소", description = '선택을 취소하고 뒤로 돌아가기')
                ], 
                placeholder="완료하신 관문을 선택 해주세요.",
                custom_id = 'check_commander_4'
                )
                row = create_actionrow(select)
                await ctx.edit_origin(content = '``🌷클리어하신 관문을 선택 해주세요.``', components = [row])
            elif ctx.selected_options[0] == '아르고스':
                select = create_select(
                options = [
                create_select_option("1페이즈 클리어", value = "1페이즈 클리어", description = '어비스 레이드 아르고스 1페이즈 클리어'),
                create_select_option("2페이즈 클리어", value = "2페이즈 클리어", description = '어비스 레이드 아르고스 2페이즈 클리어'),
                create_select_option("3페이즈 클리어", value = "3페이즈 클리어", description = '어비스 레이드 아르고스 3페이즈 클리어'),
                create_select_option("취소", value = "취소", description = '선택을 취소하고 뒤로 돌아가기')
                ], 
                placeholder="완료하신 페이즈를 선택 해주세요.",
                custom_id = 'check_abyss_1'
                )
                row = create_actionrow(select)
                await ctx.edit_origin(content = '``🌷클리어하신 페이즈를 선택 해주세요.``', components = [row])
    except:
        components = [
        create_button(label= '일일', style = 3, custom_id = 'user_date'),
        create_button(label = '주간', style = 1, custom_id = 'user_week'),
        create_button(label = '변경', style = 2, custom_id = 'user_change'),
        create_button(label = '초기화', style = 4, custom_id = 'user_reset')
        ]
        row = create_actionrow(*components)
        await ctx.edit_origin(content = '``🌷오류가 발생하였습니다.``', components = [row])


@Slash.component_callback()
async def user_week_2(ctx: SlashContext):
    await ctx.defer(edit_origin = True)
    select = create_select(
            options = [
                create_select_option("도전 어비스 던전", value = "도전 어비스 던전", description = '도전 어비스 던전 클리어'),
                create_select_option("도전 가디언 토벌", value = "도전 가디언 토벌", description = '도전 가디언 토벌 클리어'),
                create_select_option("취소", value = "취소", description = '선택을 취소하고 뒤로 돌아가기')
                ], 
                placeholder="완료하신 컨텐츠를 선택 해주세요.",
                custom_id = 'check_weeker'
                )
    row = create_actionrow(select)
    await ctx.edit_origin(content = '``🌷완료하신 주간 컨텐츠를 선택 해주세요.``', components = [row])


@Slash.component_callback()
async def check_weeker(ctx: SlashContext):
    await ctx.defer(edit_origin = True)
    with open(f'{ctx.author.id}/980113.bin', 'rb') as f:
        user = pickle.load(f)
    resource = requests.get(f'https://lostark.game.onstove.com/Profile/Character/{user["마지막으로 저장된 캐릭터"]}')
    source = resource.text
    soup = BeautifulSoup(source, 'lxml')
    try:
        if ctx.selected_options[0] == '취소':
            components = [
            create_button(label= '군단장 레이드', style = 1, custom_id = 'user_week_1'),
            create_button(label = '도전 레이드', style = 1, custom_id = 'user_week_2'),
            create_button(label = '취소', style = 2, custom_id = 'user_back')
            ]
            row = create_actionrow(*components)
            await ctx.edit_origin(content = '``🌷선택을 취소했습니다.``', components = [row])
        else:
            if ctx.selected_options[0] == '도전 어비스 던전':
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'rb') as f:
                    userData = pickle.load(f)
                userData['도전 어비스 던전'] = '완료'
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'wb') as f:
                    pickle.dump(userData, f)
                components = [
                create_button(label= '일일', style = 3, custom_id = 'user_date'),
                create_button(label = '주간', style = 1, custom_id = 'user_week'),
                create_button(label = '변경', style = 2, custom_id = 'user_change'),
                create_button(label = '초기화', style = 4, custom_id = 'user_reset')
                ]
                row = create_actionrow(*components)
                embed = discord.Embed(color = 0x2F3136)
                embed.add_field(name = f"> ``🌷{user['마지막으로 저장된 캐릭터']}``", value = f"> ``{soup.find('img', class_ = 'profile-character-info__img').attrs['alt']}``", inline = True)
                embed.add_field(name = f"> ``📕가디언 토벌``", value = f"> ``{userData['가디언 토벌']}``", inline = True)
                embed.add_field(name = f"> ``📕카오스 던전``", value = f"> ``{userData['카오스 던전']}``", inline = True)
                embed.add_field(name = f"``🔯발탄``", value = f"``{userData['발탄']}``", inline = True)
                embed.add_field(name = f"``🔯비아키스``", value = f"``{userData['비아키스']}``", inline = True)
                embed.add_field(name = f"``🔯쿠크세이튼``", value = f"``{userData['쿠크세이튼']}``", inline = True)
                embed.add_field(name = f"``🔯아브렐슈드``", value = f"``{userData['아브렐슈드']}``", inline = True)
                embed.add_field(name = f"``🔯아르고스``", value = f"``{userData['아르고스']}``", inline = True)
                embed.add_field(name = f"⠀", value = f"⠀", inline = True)
                embed.add_field(name = f"``👑도전 어비스 던전``", value = f"``{userData['도전 어비스 던전']}``", inline = True)
                embed.add_field(name = f"``👑도전 가디언 토벌``", value = f"``{userData['도전 가디언 토벌']}``", inline = True)
                await ctx.edit_origin(content = '``🌷해당 캐릭터의 컨텐츠 진행 정보입니다.``', embed = embed, components = [row])
            elif ctx.selected_options[0] == '도전 가디언 토벌':
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'rb') as f:
                    userData = pickle.load(f)
                userData['도전 가디언 토벌'] = '완료'
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'wb') as f:
                    pickle.dump(userData, f)
                components = [
                create_button(label= '일일', style = 3, custom_id = 'user_date'),
                create_button(label = '주간', style = 1, custom_id = 'user_week'),
                create_button(label = '변경', style = 2, custom_id = 'user_change'),
                create_button(label = '초기화', style = 4, custom_id = 'user_reset')
                ]
                row = create_actionrow(*components)
                embed = discord.Embed(color = 0x2F3136)
                embed.add_field(name = f"> ``🌷{user['마지막으로 저장된 캐릭터']}``", value = f"> ``{soup.find('img', class_ = 'profile-character-info__img').attrs['alt']}``", inline = True)
                embed.add_field(name = f"> ``📕가디언 토벌``", value = f"> ``{userData['가디언 토벌']}``", inline = True)
                embed.add_field(name = f"> ``📕카오스 던전``", value = f"> ``{userData['카오스 던전']}``", inline = True)
                embed.add_field(name = f"``🔯발탄``", value = f"``{userData['발탄']}``", inline = True)
                embed.add_field(name = f"``🔯비아키스``", value = f"``{userData['비아키스']}``", inline = True)
                embed.add_field(name = f"``🔯쿠크세이튼``", value = f"``{userData['쿠크세이튼']}``", inline = True)
                embed.add_field(name = f"``🔯아브렐슈드``", value = f"``{userData['아브렐슈드']}``", inline = True)
                embed.add_field(name = f"``🔯아르고스``", value = f"``{userData['아르고스']}``", inline = True)
                embed.add_field(name = f"⠀", value = f"⠀", inline = True)
                embed.add_field(name = f"``👑도전 어비스 던전``", value = f"``{userData['도전 어비스 던전']}``", inline = True)
                embed.add_field(name = f"``👑도전 가디언 토벌``", value = f"``{userData['도전 가디언 토벌']}``", inline = True)
                await ctx.edit_origin(content = '``🌷해당 캐릭터의 컨텐츠 진행 정보입니다.``', embed = embed, components = [row])
    except:
        components = [
        create_button(label= '일일', style = 3, custom_id = 'user_date'),
        create_button(label = '주간', style = 1, custom_id = 'user_week'),
        create_button(label = '변경', style = 2, custom_id = 'user_change'),
        create_button(label = '초기화', style = 4, custom_id = 'user_reset')
        ]
        row = create_actionrow(*components)
        await ctx.edit_origin(content = '``🌷오류가 발생하였습니다.``', components = [row])


@Slash.component_callback()
async def check_commander_1(ctx: SlashContext):
    await ctx.defer(edit_origin = True)
    with open(f'{ctx.author.id}/980113.bin', 'rb') as f:
        user = pickle.load(f)
    resource = requests.get(f'https://lostark.game.onstove.com/Profile/Character/{user["마지막으로 저장된 캐릭터"]}')
    source = resource.text
    soup = BeautifulSoup(source, 'lxml')
    try:
        if ctx.selected_options[0] == '취소':
            components = [
            create_button(label= '군단장 레이드', style = 1, custom_id = 'user_week_1'),
            create_button(label = '도전 레이드', style = 1, custom_id = 'user_week_2'),
            create_button(label = '취소', style = 2, custom_id = 'user_back')
            ]
            row = create_actionrow(*components)
            await ctx.edit_origin(content = '``🌷선택을 취소했습니다.``', components = [row])
        else:
            if ctx.selected_options[0] == '1관문 클리어':
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'rb') as f:
                    userData = pickle.load(f)
                userData['발탄'] = '1관문 클리어'
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'wb') as f:
                    pickle.dump(userData, f)
                components = [
                create_button(label= '일일', style = 3, custom_id = 'user_date'),
                create_button(label = '주간', style = 1, custom_id = 'user_week'),
                create_button(label = '변경', style = 2, custom_id = 'user_change'),
                create_button(label = '초기화', style = 4, custom_id = 'user_reset')
                ]
                row = create_actionrow(*components)
                embed = discord.Embed(color = 0x2F3136)
                embed.add_field(name = f"> ``🌷{user['마지막으로 저장된 캐릭터']}``", value = f"> ``{soup.find('img', class_ = 'profile-character-info__img').attrs['alt']}``", inline = True)
                embed.add_field(name = f"> ``📕가디언 토벌``", value = f"> ``{userData['가디언 토벌']}``", inline = True)
                embed.add_field(name = f"> ``📕카오스 던전``", value = f"> ``{userData['카오스 던전']}``", inline = True)
                embed.add_field(name = f"``🔯발탄``", value = f"``{userData['발탄']}``", inline = True)
                embed.add_field(name = f"``🔯비아키스``", value = f"``{userData['비아키스']}``", inline = True)
                embed.add_field(name = f"``🔯쿠크세이튼``", value = f"``{userData['쿠크세이튼']}``", inline = True)
                embed.add_field(name = f"``🔯아브렐슈드``", value = f"``{userData['아브렐슈드']}``", inline = True)
                embed.add_field(name = f"``🔯아르고스``", value = f"``{userData['아르고스']}``", inline = True)
                embed.add_field(name = f"⠀", value = f"⠀", inline = True)
                embed.add_field(name = f"``👑도전 어비스 던전``", value = f"``{userData['도전 어비스 던전']}``", inline = True)
                embed.add_field(name = f"``👑도전 가디언 토벌``", value = f"``{userData['도전 가디언 토벌']}``", inline = True)
                await ctx.edit_origin(content = '``🌷해당 캐릭터의 컨텐츠 진행 정보입니다.``', embed = embed, components = [row])
            elif ctx.selected_options[0] == '2관문 클리어':
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'rb') as f:
                    userData = pickle.load(f)
                userData['발탄'] = '2관문 클리어'
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'wb') as f:
                    pickle.dump(userData, f)
                components = [
                create_button(label= '일일', style = 3, custom_id = 'user_date'),
                create_button(label = '주간', style = 1, custom_id = 'user_week'),
                create_button(label = '변경', style = 2, custom_id = 'user_change'),
                create_button(label = '초기화', style = 4, custom_id = 'user_reset')
                ]
                row = create_actionrow(*components)
                embed = discord.Embed(color = 0x2F3136)
                embed.add_field(name = f"> ``🌷{user['마지막으로 저장된 캐릭터']}``", value = f"> ``{soup.find('img', class_ = 'profile-character-info__img').attrs['alt']}``", inline = True)
                embed.add_field(name = f"> ``📕가디언 토벌``", value = f"> ``{userData['가디언 토벌']}``", inline = True)
                embed.add_field(name = f"> ``📕카오스 던전``", value = f"> ``{userData['카오스 던전']}``", inline = True)
                embed.add_field(name = f"``🔯발탄``", value = f"``{userData['발탄']}``", inline = True)
                embed.add_field(name = f"``🔯비아키스``", value = f"``{userData['비아키스']}``", inline = True)
                embed.add_field(name = f"``🔯쿠크세이튼``", value = f"``{userData['쿠크세이튼']}``", inline = True)
                embed.add_field(name = f"``🔯아브렐슈드``", value = f"``{userData['아브렐슈드']}``", inline = True)
                embed.add_field(name = f"``🔯아르고스``", value = f"``{userData['아르고스']}``", inline = True)
                embed.add_field(name = f"⠀", value = f"⠀", inline = True)
                embed.add_field(name = f"``👑도전 어비스 던전``", value = f"``{userData['도전 어비스 던전']}``", inline = True)
                embed.add_field(name = f"``👑도전 가디언 토벌``", value = f"``{userData['도전 가디언 토벌']}``", inline = True)
                await ctx.edit_origin(content = '``🌷해당 캐릭터의 컨텐츠 진행 정보입니다.``', embed = embed, components = [row])
    except:
        components = [
        create_button(label= '일일', style = 3, custom_id = 'user_date'),
        create_button(label = '주간', style = 1, custom_id = 'user_week'),
        create_button(label = '변경', style = 2, custom_id = 'user_change'),
        create_button(label = '초기화', style = 4, custom_id = 'user_reset')
        ]
        row = create_actionrow(*components)
        await ctx.edit_origin(content = '``🌷오류가 발생하였습니다.``', components = [row])


@Slash.component_callback()
async def check_commander_2(ctx: SlashContext):
    await ctx.defer(edit_origin = True)
    with open(f'{ctx.author.id}/980113.bin', 'rb') as f:
        user = pickle.load(f)
    resource = requests.get(f'https://lostark.game.onstove.com/Profile/Character/{user["마지막으로 저장된 캐릭터"]}')
    source = resource.text
    soup = BeautifulSoup(source, 'lxml')
    try:
        if ctx.selected_options[0] == '취소':
            components = [
            create_button(label= '군단장 레이드', style = 1, custom_id = 'user_week_1'),
            create_button(label = '도전 레이드', style = 1, custom_id = 'user_week_2'),
            create_button(label = '취소', style = 2, custom_id = 'user_back')
            ]
            row = create_actionrow(*components)
            await ctx.edit_origin(content = '``🌷선택을 취소했습니다.``', components = [row])
        else:
            if ctx.selected_options[0] == '1관문 클리어':
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'rb') as f:
                    userData = pickle.load(f)
                userData['비아키스'] = '1관문 클리어'
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'wb') as f:
                    pickle.dump(userData, f)
                components = [
                create_button(label= '일일', style = 3, custom_id = 'user_date'),
                create_button(label = '주간', style = 1, custom_id = 'user_week'),
                create_button(label = '변경', style = 2, custom_id = 'user_change'),
                create_button(label = '초기화', style = 4, custom_id = 'user_reset')
                ]
                row = create_actionrow(*components)
                embed = discord.Embed(color = 0x2F3136)
                embed.add_field(name = f"> ``🌷{user['마지막으로 저장된 캐릭터']}``", value = f"> ``{soup.find('img', class_ = 'profile-character-info__img').attrs['alt']}``", inline = True)
                embed.add_field(name = f"> ``📕가디언 토벌``", value = f"> ``{userData['가디언 토벌']}``", inline = True)
                embed.add_field(name = f"> ``📕카오스 던전``", value = f"> ``{userData['카오스 던전']}``", inline = True)
                embed.add_field(name = f"``🔯발탄``", value = f"``{userData['발탄']}``", inline = True)
                embed.add_field(name = f"``🔯비아키스``", value = f"``{userData['비아키스']}``", inline = True)
                embed.add_field(name = f"``🔯쿠크세이튼``", value = f"``{userData['쿠크세이튼']}``", inline = True)
                embed.add_field(name = f"``🔯아브렐슈드``", value = f"``{userData['아브렐슈드']}``", inline = True)
                embed.add_field(name = f"``🔯아르고스``", value = f"``{userData['아르고스']}``", inline = True)
                embed.add_field(name = f"⠀", value = f"⠀", inline = True)
                embed.add_field(name = f"``👑도전 어비스 던전``", value = f"``{userData['도전 어비스 던전']}``", inline = True)
                embed.add_field(name = f"``👑도전 가디언 토벌``", value = f"``{userData['도전 가디언 토벌']}``", inline = True)
                await ctx.edit_origin(content = '``🌷해당 캐릭터의 컨텐츠 진행 정보입니다.``', embed = embed, components = [row])
            elif ctx.selected_options[0] == '2관문 클리어':
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'rb') as f:
                    userData = pickle.load(f)
                userData['비아키스'] = '2관문 클리어'
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'wb') as f:
                    pickle.dump(userData, f)
                components = [
                create_button(label= '일일', style = 3, custom_id = 'user_date'),
                create_button(label = '주간', style = 1, custom_id = 'user_week'),
                create_button(label = '변경', style = 2, custom_id = 'user_change'),
                create_button(label = '초기화', style = 4, custom_id = 'user_reset')
                ]
                row = create_actionrow(*components)
                embed = discord.Embed(color = 0x2F3136)
                embed.add_field(name = f"> ``🌷{user['마지막으로 저장된 캐릭터']}``", value = f"> ``{soup.find('img', class_ = 'profile-character-info__img').attrs['alt']}``", inline = True)
                embed.add_field(name = f"> ``📕가디언 토벌``", value = f"> ``{userData['가디언 토벌']}``", inline = True)
                embed.add_field(name = f"> ``📕카오스 던전``", value = f"> ``{userData['카오스 던전']}``", inline = True)
                embed.add_field(name = f"``🔯발탄``", value = f"``{userData['발탄']}``", inline = True)
                embed.add_field(name = f"``🔯비아키스``", value = f"``{userData['비아키스']}``", inline = True)
                embed.add_field(name = f"``🔯쿠크세이튼``", value = f"``{userData['쿠크세이튼']}``", inline = True)
                embed.add_field(name = f"``🔯아브렐슈드``", value = f"``{userData['아브렐슈드']}``", inline = True)
                embed.add_field(name = f"``🔯아르고스``", value = f"``{userData['아르고스']}``", inline = True)
                embed.add_field(name = f"⠀", value = f"⠀", inline = True)
                embed.add_field(name = f"``👑도전 어비스 던전``", value = f"``{userData['도전 어비스 던전']}``", inline = True)
                embed.add_field(name = f"``👑도전 가디언 토벌``", value = f"``{userData['도전 가디언 토벌']}``", inline = True)
                await ctx.edit_origin(content = '``🌷해당 캐릭터의 컨텐츠 진행 정보입니다.``', embed = embed, components = [row])
            elif ctx.selected_options[0] == '3관문 클리어':
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'rb') as f:
                    userData = pickle.load(f)
                userData['비아키스'] = '3관문 클리어'
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'wb') as f:
                    pickle.dump(userData, f)
                components = [
                create_button(label= '일일', style = 3, custom_id = 'user_date'),
                create_button(label = '주간', style = 1, custom_id = 'user_week'),
                create_button(label = '변경', style = 2, custom_id = 'user_change'),
                create_button(label = '초기화', style = 4, custom_id = 'user_reset')
                ]
                row = create_actionrow(*components)
                embed = discord.Embed(color = 0x2F3136)
                embed.add_field(name = f"> ``🌷{user['마지막으로 저장된 캐릭터']}``", value = f"> ``{soup.find('img', class_ = 'profile-character-info__img').attrs['alt']}``", inline = True)
                embed.add_field(name = f"> ``📕가디언 토벌``", value = f"> ``{userData['가디언 토벌']}``", inline = True)
                embed.add_field(name = f"> ``📕카오스 던전``", value = f"> ``{userData['카오스 던전']}``", inline = True)
                embed.add_field(name = f"``🔯발탄``", value = f"``{userData['발탄']}``", inline = True)
                embed.add_field(name = f"``🔯비아키스``", value = f"``{userData['비아키스']}``", inline = True)
                embed.add_field(name = f"``🔯쿠크세이튼``", value = f"``{userData['쿠크세이튼']}``", inline = True)
                embed.add_field(name = f"``🔯아브렐슈드``", value = f"``{userData['아브렐슈드']}``", inline = True)
                embed.add_field(name = f"``🔯아르고스``", value = f"``{userData['아르고스']}``", inline = True)
                embed.add_field(name = f"⠀", value = f"⠀", inline = True)
                embed.add_field(name = f"``👑도전 어비스 던전``", value = f"``{userData['도전 어비스 던전']}``", inline = True)
                embed.add_field(name = f"``👑도전 가디언 토벌``", value = f"``{userData['도전 가디언 토벌']}``", inline = True)
                await ctx.edit_origin(content = '``🌷해당 캐릭터의 컨텐츠 진행 정보입니다.``', embed = embed, components = [row])
    except:
        components = [
        create_button(label= '일일', style = 3, custom_id = 'user_date'),
        create_button(label = '주간', style = 1, custom_id = 'user_week'),
        create_button(label = '변경', style = 2, custom_id = 'user_change'),
        create_button(label = '초기화', style = 4, custom_id = 'user_reset')
        ]
        row = create_actionrow(*components)
        await ctx.edit_origin(content = '``🌷오류가 발생하였습니다.``', components = [row])


@Slash.component_callback()
async def check_commander_3(ctx: SlashContext):
    await ctx.defer(edit_origin = True)
    with open(f'{ctx.author.id}/980113.bin', 'rb') as f:
        user = pickle.load(f)
    resource = requests.get(f'https://lostark.game.onstove.com/Profile/Character/{user["마지막으로 저장된 캐릭터"]}')
    source = resource.text
    soup = BeautifulSoup(source, 'lxml')
    try:
        if ctx.selected_options[0] == '취소':
            components = [
            create_button(label= '군단장 레이드', style = 1, custom_id = 'user_week_1'),
            create_button(label = '도전 레이드', style = 1, custom_id = 'user_week_2'),
            create_button(label = '취소', style = 2, custom_id = 'user_back')
            ]
            row = create_actionrow(*components)
            await ctx.edit_origin(content = '``🌷선택을 취소했습니다.``', components = [row])
        else:
            if ctx.selected_options[0] == '1관문 클리어':
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'rb') as f:
                    userData = pickle.load(f)
                userData['쿠크세이튼'] = '1관문 클리어'
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'wb') as f:
                    pickle.dump(userData, f)
                components = [
                create_button(label= '일일', style = 3, custom_id = 'user_date'),
                create_button(label = '주간', style = 1, custom_id = 'user_week'),
                create_button(label = '변경', style = 2, custom_id = 'user_change'),
                create_button(label = '초기화', style = 4, custom_id = 'user_reset')
                ]
                row = create_actionrow(*components)
                embed = discord.Embed(color = 0x2F3136)
                embed.add_field(name = f"> ``🌷{user['마지막으로 저장된 캐릭터']}``", value = f"> ``{soup.find('img', class_ = 'profile-character-info__img').attrs['alt']}``", inline = True)
                embed.add_field(name = f"> ``📕가디언 토벌``", value = f"> ``{userData['가디언 토벌']}``", inline = True)
                embed.add_field(name = f"> ``📕카오스 던전``", value = f"> ``{userData['카오스 던전']}``", inline = True)
                embed.add_field(name = f"``🔯발탄``", value = f"``{userData['발탄']}``", inline = True)
                embed.add_field(name = f"``🔯비아키스``", value = f"``{userData['비아키스']}``", inline = True)
                embed.add_field(name = f"``🔯쿠크세이튼``", value = f"``{userData['쿠크세이튼']}``", inline = True)
                embed.add_field(name = f"``🔯아브렐슈드``", value = f"``{userData['아브렐슈드']}``", inline = True)
                embed.add_field(name = f"``🔯아르고스``", value = f"``{userData['아르고스']}``", inline = True)
                embed.add_field(name = f"⠀", value = f"⠀", inline = True)
                embed.add_field(name = f"``👑도전 어비스 던전``", value = f"``{userData['도전 어비스 던전']}``", inline = True)
                embed.add_field(name = f"``👑도전 가디언 토벌``", value = f"``{userData['도전 가디언 토벌']}``", inline = True)
                await ctx.edit_origin(content = '``🌷해당 캐릭터의 컨텐츠 진행 정보입니다.``', embed = embed, components = [row])
            elif ctx.selected_options[0] == '2관문 클리어':
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'rb') as f:
                    userData = pickle.load(f)
                userData['쿠크세이튼'] = '2관문 클리어'
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'wb') as f:
                    pickle.dump(userData, f)
                components = [
                create_button(label= '일일', style = 3, custom_id = 'user_date'),
                create_button(label = '주간', style = 1, custom_id = 'user_week'),
                create_button(label = '변경', style = 2, custom_id = 'user_change'),
                create_button(label = '초기화', style = 4, custom_id = 'user_reset')
                ]
                row = create_actionrow(*components)
                embed = discord.Embed(color = 0x2F3136)
                embed.add_field(name = f"> ``🌷{user['마지막으로 저장된 캐릭터']}``", value = f"> ``{soup.find('img', class_ = 'profile-character-info__img').attrs['alt']}``", inline = True)
                embed.add_field(name = f"> ``📕가디언 토벌``", value = f"> ``{userData['가디언 토벌']}``", inline = True)
                embed.add_field(name = f"> ``📕카오스 던전``", value = f"> ``{userData['카오스 던전']}``", inline = True)
                embed.add_field(name = f"``🔯발탄``", value = f"``{userData['발탄']}``", inline = True)
                embed.add_field(name = f"``🔯비아키스``", value = f"``{userData['비아키스']}``", inline = True)
                embed.add_field(name = f"``🔯쿠크세이튼``", value = f"``{userData['쿠크세이튼']}``", inline = True)
                embed.add_field(name = f"``🔯아브렐슈드``", value = f"``{userData['아브렐슈드']}``", inline = True)
                embed.add_field(name = f"``🔯아르고스``", value = f"``{userData['아르고스']}``", inline = True)
                embed.add_field(name = f"⠀", value = f"⠀", inline = True)
                embed.add_field(name = f"``👑도전 어비스 던전``", value = f"``{userData['도전 어비스 던전']}``", inline = True)
                embed.add_field(name = f"``👑도전 가디언 토벌``", value = f"``{userData['도전 가디언 토벌']}``", inline = True)
                await ctx.edit_origin(content = '``🌷해당 캐릭터의 컨텐츠 진행 정보입니다.``', embed = embed, components = [row])
            elif ctx.selected_options[0] == '3관문 클리어':
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'rb') as f:
                    userData = pickle.load(f)
                userData['쿠크세이튼'] = '3관문 클리어'
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'wb') as f:
                    pickle.dump(userData, f)
                components = [
                create_button(label= '일일', style = 3, custom_id = 'user_date'),
                create_button(label = '주간', style = 1, custom_id = 'user_week'),
                create_button(label = '변경', style = 2, custom_id = 'user_change'),
                create_button(label = '초기화', style = 4, custom_id = 'user_reset')
                ]
                row = create_actionrow(*components)
                embed = discord.Embed(color = 0x2F3136)
                embed.add_field(name = f"> ``🌷{user['마지막으로 저장된 캐릭터']}``", value = f"> ``{soup.find('img', class_ = 'profile-character-info__img').attrs['alt']}``", inline = True)
                embed.add_field(name = f"> ``📕가디언 토벌``", value = f"> ``{userData['가디언 토벌']}``", inline = True)
                embed.add_field(name = f"> ``📕카오스 던전``", value = f"> ``{userData['카오스 던전']}``", inline = True)
                embed.add_field(name = f"``🔯발탄``", value = f"``{userData['발탄']}``", inline = True)
                embed.add_field(name = f"``🔯비아키스``", value = f"``{userData['비아키스']}``", inline = True)
                embed.add_field(name = f"``🔯쿠크세이튼``", value = f"``{userData['쿠크세이튼']}``", inline = True)
                embed.add_field(name = f"``🔯아브렐슈드``", value = f"``{userData['아브렐슈드']}``", inline = True)
                embed.add_field(name = f"``🔯아르고스``", value = f"``{userData['아르고스']}``", inline = True)
                embed.add_field(name = f"⠀", value = f"⠀", inline = True)
                embed.add_field(name = f"``👑도전 어비스 던전``", value = f"``{userData['도전 어비스 던전']}``", inline = True)
                embed.add_field(name = f"``👑도전 가디언 토벌``", value = f"``{userData['도전 가디언 토벌']}``", inline = True)
                await ctx.edit_origin(content = '``🌷해당 캐릭터의 컨텐츠 진행 정보입니다.``', embed = embed, components = [row])
    except:
        components = [
        create_button(label= '일일', style = 3, custom_id = 'user_date'),
        create_button(label = '주간', style = 1, custom_id = 'user_week'),
        create_button(label = '변경', style = 2, custom_id = 'user_change'),
        create_button(label = '초기화', style = 4, custom_id = 'user_reset')
        ]
        row = create_actionrow(*components)
        await ctx.edit_origin(content = '``🌷오류가 발생하였습니다.``', components = [row])


@Slash.component_callback()
async def check_commander_4(ctx: SlashContext):
    await ctx.defer(edit_origin = True)
    with open(f'{ctx.author.id}/980113.bin', 'rb') as f:
        user = pickle.load(f)
    resource = requests.get(f'https://lostark.game.onstove.com/Profile/Character/{user["마지막으로 저장된 캐릭터"]}')
    source = resource.text
    soup = BeautifulSoup(source, 'lxml')
    try:
        if ctx.selected_options[0] == '취소':
            components = [
            create_button(label= '군단장 레이드', style = 1, custom_id = 'user_week_1'),
            create_button(label = '도전 레이드', style = 1, custom_id = 'user_week_2'),
            create_button(label = '취소', style = 2, custom_id = 'user_back')
            ]
            row = create_actionrow(*components)
            await ctx.edit_origin(content = '``🌷선택을 취소했습니다.``', components = [row])
        else:
            if ctx.selected_options[0] == '1~2관문 클리어':
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'rb') as f:
                    userData = pickle.load(f)
                userData['아브렐슈드'] = '1~2관문 클리어'
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'wb') as f:
                    pickle.dump(userData, f)
                components = [
                create_button(label= '일일', style = 3, custom_id = 'user_date'),
                create_button(label = '주간', style = 1, custom_id = 'user_week'),
                create_button(label = '변경', style = 2, custom_id = 'user_change'),
                create_button(label = '초기화', style = 4, custom_id = 'user_reset')
                ]
                row = create_actionrow(*components)
                embed = discord.Embed(color = 0x2F3136)
                embed.add_field(name = f"> ``🌷{user['마지막으로 저장된 캐릭터']}``", value = f"> ``{soup.find('img', class_ = 'profile-character-info__img').attrs['alt']}``", inline = True)
                embed.add_field(name = f"> ``📕가디언 토벌``", value = f"> ``{userData['가디언 토벌']}``", inline = True)
                embed.add_field(name = f"> ``📕카오스 던전``", value = f"> ``{userData['카오스 던전']}``", inline = True)
                embed.add_field(name = f"``🔯발탄``", value = f"``{userData['발탄']}``", inline = True)
                embed.add_field(name = f"``🔯비아키스``", value = f"``{userData['비아키스']}``", inline = True)
                embed.add_field(name = f"``🔯쿠크세이튼``", value = f"``{userData['쿠크세이튼']}``", inline = True)
                embed.add_field(name = f"``🔯아브렐슈드``", value = f"``{userData['아브렐슈드']}``", inline = True)
                embed.add_field(name = f"``🔯아르고스``", value = f"``{userData['아르고스']}``", inline = True)
                embed.add_field(name = f"⠀", value = f"⠀", inline = True)
                embed.add_field(name = f"``👑도전 어비스 던전``", value = f"``{userData['도전 어비스 던전']}``", inline = True)
                embed.add_field(name = f"``👑도전 가디언 토벌``", value = f"``{userData['도전 가디언 토벌']}``", inline = True)
                await ctx.edit_origin(content = '``🌷해당 캐릭터의 컨텐츠 진행 정보입니다.``', embed = embed, components = [row])
            elif ctx.selected_options[0] == '3~4관문 클리어':
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'rb') as f:
                    userData = pickle.load(f)
                userData['아브렐슈드'] = '3~4관문 클리어'
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'wb') as f:
                    pickle.dump(userData, f)
                components = [
                create_button(label= '일일', style = 3, custom_id = 'user_date'),
                create_button(label = '주간', style = 1, custom_id = 'user_week'),
                create_button(label = '변경', style = 2, custom_id = 'user_change'),
                create_button(label = '초기화', style = 4, custom_id = 'user_reset')
                ]
                row = create_actionrow(*components)
                embed = discord.Embed(color = 0x2F3136)
                embed.add_field(name = f"> ``🌷{user['마지막으로 저장된 캐릭터']}``", value = f"> ``{soup.find('img', class_ = 'profile-character-info__img').attrs['alt']}``", inline = True)
                embed.add_field(name = f"> ``📕가디언 토벌``", value = f"> ``{userData['가디언 토벌']}``", inline = True)
                embed.add_field(name = f"> ``📕카오스 던전``", value = f"> ``{userData['카오스 던전']}``", inline = True)
                embed.add_field(name = f"``🔯발탄``", value = f"``{userData['발탄']}``", inline = True)
                embed.add_field(name = f"``🔯비아키스``", value = f"``{userData['비아키스']}``", inline = True)
                embed.add_field(name = f"``🔯쿠크세이튼``", value = f"``{userData['쿠크세이튼']}``", inline = True)
                embed.add_field(name = f"``🔯아브렐슈드``", value = f"``{userData['아브렐슈드']}``", inline = True)
                embed.add_field(name = f"``🔯아르고스``", value = f"``{userData['아르고스']}``", inline = True)
                embed.add_field(name = f"⠀", value = f"⠀", inline = True)
                embed.add_field(name = f"``👑도전 어비스 던전``", value = f"``{userData['도전 어비스 던전']}``", inline = True)
                embed.add_field(name = f"``👑도전 가디언 토벌``", value = f"``{userData['도전 가디언 토벌']}``", inline = True)
                await ctx.edit_origin(content = '``🌷해당 캐릭터의 컨텐츠 진행 정보입니다.``', embed = embed, components = [row])
            elif ctx.selected_options[0] == '5~6관문 클리어':
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'rb') as f:
                    userData = pickle.load(f)
                userData['아브렐슈드'] = '5~6관문 클리어'
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'wb') as f:
                    pickle.dump(userData, f)
                components = [
                create_button(label= '일일', style = 3, custom_id = 'user_date'),
                create_button(label = '주간', style = 1, custom_id = 'user_week'),
                create_button(label = '변경', style = 2, custom_id = 'user_change'),
                create_button(label = '초기화', style = 4, custom_id = 'user_reset')
                ]
                row = create_actionrow(*components)
                embed = discord.Embed(color = 0x2F3136)
                embed.add_field(name = f"> ``🌷{user['마지막으로 저장된 캐릭터']}``", value = f"> ``{soup.find('img', class_ = 'profile-character-info__img').attrs['alt']}``", inline = True)
                embed.add_field(name = f"> ``📕가디언 토벌``", value = f"> ``{userData['가디언 토벌']}``", inline = True)
                embed.add_field(name = f"> ``📕카오스 던전``", value = f"> ``{userData['카오스 던전']}``", inline = True)
                embed.add_field(name = f"``🔯발탄``", value = f"``{userData['발탄']}``", inline = True)
                embed.add_field(name = f"``🔯비아키스``", value = f"``{userData['비아키스']}``", inline = True)
                embed.add_field(name = f"``🔯쿠크세이튼``", value = f"``{userData['쿠크세이튼']}``", inline = True)
                embed.add_field(name = f"``🔯아브렐슈드``", value = f"``{userData['아브렐슈드']}``", inline = True)
                embed.add_field(name = f"``🔯아르고스``", value = f"``{userData['아르고스']}``", inline = True)
                embed.add_field(name = f"⠀", value = f"⠀", inline = True)
                embed.add_field(name = f"``👑도전 어비스 던전``", value = f"``{userData['도전 어비스 던전']}``", inline = True)
                embed.add_field(name = f"``👑도전 가디언 토벌``", value = f"``{userData['도전 가디언 토벌']}``", inline = True)
                await ctx.edit_origin(content = '``🌷해당 캐릭터의 컨텐츠 진행 정보입니다.``', embed = embed, components = [row])
    except:
        components = [
        create_button(label= '일일', style = 3, custom_id = 'user_date'),
        create_button(label = '주간', style = 1, custom_id = 'user_week'),
        create_button(label = '변경', style = 2, custom_id = 'user_change'),
        create_button(label = '초기화', style = 4, custom_id = 'user_reset')
        ]
        row = create_actionrow(*components)
        await ctx.edit_origin(content = '``🌷오류가 발생하였습니다.``', components = [row])


@Slash.component_callback()
async def check_abyss_1(ctx: SlashContext):
    await ctx.defer(edit_origin = True)
    with open(f'{ctx.author.id}/980113.bin', 'rb') as f:
        user = pickle.load(f)
    resource = requests.get(f'https://lostark.game.onstove.com/Profile/Character/{user["마지막으로 저장된 캐릭터"]}')
    source = resource.text
    soup = BeautifulSoup(source, 'lxml')
    try:
        if ctx.selected_options[0] == '취소':
            components = [
            create_button(label= '군단장 레이드', style = 1, custom_id = 'user_week_1'),
            create_button(label = '도전 레이드', style = 1, custom_id = 'user_week_2'),
            create_button(label = '취소', style = 2, custom_id = 'user_back')
            ]
            row = create_actionrow(*components)
            await ctx.edit_origin(content = '``🌷선택을 취소했습니다.``', components = [row])
        else:
            if ctx.selected_options[0] == '1페이즈 클리어':
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'rb') as f:
                    userData = pickle.load(f)
                userData['아르고스'] = '1페이즈 클리어'
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'wb') as f:
                    pickle.dump(userData, f)
                components = [
                create_button(label= '일일', style = 3, custom_id = 'user_date'),
                create_button(label = '주간', style = 1, custom_id = 'user_week'),
                create_button(label = '변경', style = 2, custom_id = 'user_change'),
                create_button(label = '초기화', style = 4, custom_id = 'user_reset')
                ]
                row = create_actionrow(*components)
                embed = discord.Embed(color = 0x2F3136)
                embed.add_field(name = f"> ``🌷{user['마지막으로 저장된 캐릭터']}``", value = f"> ``{soup.find('img', class_ = 'profile-character-info__img').attrs['alt']}``", inline = True)
                embed.add_field(name = f"> ``📕가디언 토벌``", value = f"> ``{userData['가디언 토벌']}``", inline = True)
                embed.add_field(name = f"> ``📕카오스 던전``", value = f"> ``{userData['카오스 던전']}``", inline = True)
                embed.add_field(name = f"``🔯발탄``", value = f"``{userData['발탄']}``", inline = True)
                embed.add_field(name = f"``🔯비아키스``", value = f"``{userData['비아키스']}``", inline = True)
                embed.add_field(name = f"``🔯쿠크세이튼``", value = f"``{userData['쿠크세이튼']}``", inline = True)
                embed.add_field(name = f"``🔯아브렐슈드``", value = f"``{userData['아브렐슈드']}``", inline = True)
                embed.add_field(name = f"``🔯아르고스``", value = f"``{userData['아르고스']}``", inline = True)
                embed.add_field(name = f"⠀", value = f"⠀", inline = True)
                embed.add_field(name = f"``👑도전 어비스 던전``", value = f"``{userData['도전 어비스 던전']}``", inline = True)
                embed.add_field(name = f"``👑도전 가디언 토벌``", value = f"``{userData['도전 가디언 토벌']}``", inline = True)
                await ctx.edit_origin(content = '``🌷해당 캐릭터의 컨텐츠 진행 정보입니다.``', embed = embed, components = [row])
            elif ctx.selected_options[0] == '2페이즈 클리어':
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'rb') as f:
                    userData = pickle.load(f)
                userData['아르고스'] = '2페이즈 클리어'
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'wb') as f:
                    pickle.dump(userData, f)
                components = [
                create_button(label= '일일', style = 3, custom_id = 'user_date'),
                create_button(label = '주간', style = 1, custom_id = 'user_week'),
                create_button(label = '변경', style = 2, custom_id = 'user_change'),
                create_button(label = '초기화', style = 4, custom_id = 'user_reset')
                ]
                row = create_actionrow(*components)
                embed = discord.Embed(color = 0x2F3136)
                embed.add_field(name = f"> ``🌷{user['마지막으로 저장된 캐릭터']}``", value = f"> ``{soup.find('img', class_ = 'profile-character-info__img').attrs['alt']}``", inline = True)
                embed.add_field(name = f"> ``📕가디언 토벌``", value = f"> ``{userData['가디언 토벌']}``", inline = True)
                embed.add_field(name = f"> ``📕카오스 던전``", value = f"> ``{userData['카오스 던전']}``", inline = True)
                embed.add_field(name = f"``🔯발탄``", value = f"``{userData['발탄']}``", inline = True)
                embed.add_field(name = f"``🔯비아키스``", value = f"``{userData['비아키스']}``", inline = True)
                embed.add_field(name = f"``🔯쿠크세이튼``", value = f"``{userData['쿠크세이튼']}``", inline = True)
                embed.add_field(name = f"``🔯아브렐슈드``", value = f"``{userData['아브렐슈드']}``", inline = True)
                embed.add_field(name = f"``🔯아르고스``", value = f"``{userData['아르고스']}``", inline = True)
                embed.add_field(name = f"⠀", value = f"⠀", inline = True)
                embed.add_field(name = f"``👑도전 어비스 던전``", value = f"``{userData['도전 어비스 던전']}``", inline = True)
                embed.add_field(name = f"``👑도전 가디언 토벌``", value = f"``{userData['도전 가디언 토벌']}``", inline = True)
                await ctx.edit_origin(content = '``🌷해당 캐릭터의 컨텐츠 진행 정보입니다.``', embed = embed, components = [row])
            elif ctx.selected_options[0] == '3페이즈 클리어':
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'rb') as f:
                    userData = pickle.load(f)
                userData['아르고스'] = '3페이즈 클리어'
                with open(f'{ctx.author.id}/{user["마지막으로 저장된 캐릭터"]}.bin', 'wb') as f:
                    pickle.dump(userData, f)
                components = [
                create_button(label= '일일', style = 3, custom_id = 'user_date'),
                create_button(label = '주간', style = 1, custom_id = 'user_week'),
                create_button(label = '변경', style = 2, custom_id = 'user_change'),
                create_button(label = '초기화', style = 4, custom_id = 'user_reset')
                ]
                row = create_actionrow(*components)
                embed = discord.Embed(color = 0x2F3136)
                embed.add_field(name = f"> ``🌷{user['마지막으로 저장된 캐릭터']}``", value = f"> ``{soup.find('img', class_ = 'profile-character-info__img').attrs['alt']}``", inline = True)
                embed.add_field(name = f"> ``📕가디언 토벌``", value = f"> ``{userData['가디언 토벌']}``", inline = True)
                embed.add_field(name = f"> ``📕카오스 던전``", value = f"> ``{userData['카오스 던전']}``", inline = True)
                embed.add_field(name = f"``🔯발탄``", value = f"``{userData['발탄']}``", inline = True)
                embed.add_field(name = f"``🔯비아키스``", value = f"``{userData['비아키스']}``", inline = True)
                embed.add_field(name = f"``🔯쿠크세이튼``", value = f"``{userData['쿠크세이튼']}``", inline = True)
                embed.add_field(name = f"``🔯아브렐슈드``", value = f"``{userData['아브렐슈드']}``", inline = True)
                embed.add_field(name = f"``🔯아르고스``", value = f"``{userData['아르고스']}``", inline = True)
                embed.add_field(name = f"⠀", value = f"⠀", inline = True)
                embed.add_field(name = f"``👑도전 어비스 던전``", value = f"``{userData['도전 어비스 던전']}``", inline = True)
                embed.add_field(name = f"``👑도전 가디언 토벌``", value = f"``{userData['도전 가디언 토벌']}``", inline = True)
                await ctx.edit_origin(content = '``🌷해당 캐릭터의 컨텐츠 진행 정보입니다.``', embed = embed, components = [row])
    except:
        components = [
        create_button(label= '일일', style = 3, custom_id = 'user_date'),
        create_button(label = '주간', style = 1, custom_id = 'user_week'),
        create_button(label = '변경', style = 2, custom_id = 'user_change'),
        create_button(label = '초기화', style = 4, custom_id = 'user_reset')
        ]
        row = create_actionrow(*components)
        await ctx.edit_origin(content = '``🌷오류가 발생하였습니다.``', components = [row])
        
        
Seagami.run(token)
