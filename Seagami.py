import discord
import asyncio
import SeagamiCommandsListening
import SeagamiNotice
from discord.ext import commands


token = "ODc1OTU4ODEzMzE5MTA2NjAw.YRdGNw.PEJaZghHmbhZUIq-chrPvip7ZNY"
intents = discord.Intents.all()
seagami = commands.Bot(command_prefix='.', intents = intents)


@seagami.event
async def on_ready():
    await seagami.change_presence(status=discord.Status.online)
    print(seagami.user.name)
    while True:
        print ("이전 공지 : ", SeagamiNotice.b['title'])
        print ("새로운 공지 : ", SeagamiNotice.a['title'])
        if SeagamiNotice.a['title'] == SeagamiNotice.b['title']:
            print("새 공지사항이 없습니다.")
        else:
            print('알림 채널에 새 공지사항을 등록합니다.')
            embed = discord.Embed(color = 0xff9a9e) 
            embed.add_field(name = f"> {SeagamiNotice.a['title']}", value = f":heart_decoration: [바로가기]({SeagamiNotice.a['Link']})", inline = False)
            embed.set_footer(text = "로스트아크 점검 시, 봇의 기능이 제한됩니다.")
            await seagami.get_channel(int(878004091505221643)).send(embed = embed)
        await asyncio.sleep(335)


@seagami.event
async def on_member_join(member):
    message_ = "> :heart_decoration: <@{}>님, 새가미와 아이들에 오신 걸 환영합니다.".format(str(member.id))
    embed = discord.Embed(description = message_, color = 0xff9a9e)
    embed.set_footer(text = "잠시 후 자동으로 역할이 부여됩니다.")
    await seagami.get_channel(int(879993490996600852)).send(embed = embed)
    await asyncio.sleep(10)
    await member.add_roles(seagami.get_guild(int(870543165004849152)).get_role(int(870552731419566111)))


@seagami.command()
async def 입장(ctx):
    if ctx.author.bot:
        return None
    if (ctx.channel.id == int(878003511961464883)):
        await asyncio.sleep(1)
        await seagami.get_channel(int(878003511961464883)).purge(limit=1)
        await SeagamiCommandsListening.commands_Listening.in_(ctx)
    else:
        embed = discord.Embed(description = "> :heart_decoration: 해당 명령어는 명령어 채널을 이용해주시기 바랍니다.", color = 0xff9a9e)
        await ctx.channel.send(embed = embed)


@seagami.command()
async def 퇴장(ctx):
    if ctx.author.bot:
        return None
    if (ctx.channel.id == int(878003511961464883)):
        await asyncio.sleep(1)
        await seagami.get_channel(int(878003511961464883)).purge(limit=1)
        await SeagamiCommandsListening.commands_Listening.out_(ctx)
    else:
        embed = discord.Embed(description = "> :heart_decoration: 해당 명령어는 명령어 채널을 이용해주시기 바랍니다.", color = 0xff9a9e)
        await ctx.channel.send(embed = embed)


@seagami.command()
async def 재생(ctx, url):
    if ctx.author.bot:
        return None
    if (ctx.channel.id == int(878003511961464883)):
        await asyncio.sleep(1)
        await seagami.get_channel(int(878003511961464883)).purge(limit=1)
        await SeagamiCommandsListening.commands_Listening.play_(ctx, url)
    else:
        embed = discord.Embed(description = "> :heart_decoration: 해당 명령어는 명령어 채널을 이용해주시기 바랍니다.", color = 0xff9a9e)
        await ctx.channel.send(embed = embed)


@seagami.command()
async def 일시정지(ctx):
    if ctx.author.bot:
        return None
    if (ctx.channel.id == int(878003511961464883)):
        await asyncio.sleep(1)
        await seagami.get_channel(int(878003511961464883)).purge(limit=1)
        await SeagamiCommandsListening.commands_Listening.pause_(ctx)
    else:
        embed = discord.Embed(description = "> :heart_decoration: 해당 명령어는 명령어 채널을 이용해주시기 바랍니다.", color = 0xff9a9e)
        await ctx.channel.send(embed = embed)


@seagami.command()
async def 다시듣기(ctx):
    if ctx.author.bot:
        return None
    if (ctx.channel.id == int(878003511961464883)):
        await asyncio.sleep(1)
        await seagami.get_channel(int(878003511961464883)).purge(limit=1)
        await SeagamiCommandsListening.commands_Listening.resume_(ctx)
    else:
        embed = discord.Embed(description = "> :heart_decoration: 해당 명령어는 명령어 채널을 이용해주시기 바랍니다.", color = 0xff9a9e)
        await ctx.channel.send(embed = embed)


@seagami.command()
async def 그만듣기(ctx):
    if ctx.author.bot:
        return None
    if (ctx.channel.id == int(878003511961464883)):
        await asyncio.sleep(1)
        await seagami.get_channel(int(878003511961464883)).purge(limit=1)
        await SeagamiCommandsListening.commands_Listening.stop_(ctx)
    else:
        embed = discord.Embed(description = "> :heart_decoration: 해당 명령어는 명령어 채널을 이용해주시기 바랍니다.", color = 0xff9a9e)
        await ctx.channel.send(embed = embed)


@seagami.command()
async def 반복재생(ctx, url):
    if ctx.author.bot:
        return None
    if (ctx.channel.id == int(878003511961464883)):
        await asyncio.sleep(1)
        await seagami.get_channel(int(878003511961464883)).purge(limit=1)
        await SeagamiCommandsListening.commands_Listening.replay_(ctx, url)
    else:
        embed = discord.Embed(description = "> :heart_decoration: 해당 명령어는 명령어 채널을 이용해주시기 바랍니다.", color = 0xff9a9e)
        await ctx.channel.send(embed = embed)


seagami.run(token)
