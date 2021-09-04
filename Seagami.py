import discord
import asyncio
import SeagamiCommandsListening
import SeagamiNotice
import SeagamiCharacter
from discord.ext import commands
from discord_components import DiscordComponents, Button


token = "ODc1OTU4ODEzMzE5MTA2NjAw.YRdGNw.PEJaZghHmbhZUIq-chrPvip7ZNY"
intents = discord.Intents.all()
seagami = commands.Bot(command_prefix='.', intents = intents)


@seagami.event
async def on_ready():
    await seagami.change_presence(status=discord.Status.online)
    print('[알림]디스코드 봇 서비스가 시작되었습니다...', seagami.user.name)
    while True:
        if SeagamiNotice.a['title'] == SeagamiNotice.b['title']:
            print('')
        else:
            embed = discord.Embed(color = 0xff9a9e)
            embed.add_field(name = "```🌷로스트아크 공지사항```", value = "``🌷로스트아크 점검 시, 봇의 기능이 제한됩니다.``", inline = False)
            embed.add_field(name = f"```👑 {SeagamiNotice.a['title']}```", value = '``📕 추가 정보를 확인하려면 아래의 바로가기 버튼을 눌러주세요.``', inline = False)
            buttons = [Button(label = "바로가기", style = 5, url = f"{SeagamiNotice.a['Link']}", custom_id="Notice")]
            await seagami.get_channel(int(878004091505221643)).send(embed = embed, components = buttons)
        await asyncio.sleep(335)


@seagami.event
async def on_member_join(member):
    message_ = "<@{}>".format(str(member.id))
    embed = discord.Embed(color = 0xff9a9e)
    embed.add_field(name = "```🌷환영해요.```", value = f"``🌷``{message_}``님, 새가미와 아이들에 오신 걸 환영합니다.``", inline = False)
    buttons = [Button(label = "역할 받기", style = 4, custom_id = "4")]
    await seagami.get_channel(int(879993490996600852)).send(embed = embed, components = buttons)
    interaction = await seagami.wait_for(
        "button_click", check = lambda inter: inter.custom_id == "4"
    )
    await member.add_roles(seagami.get_guild(int(870543165004849152)).get_role(int(870552731419566111)))
    await interaction.send(content = "공격대 역할을 받았습니다.")


@seagami.command()
async def 입장(ctx):
    if (ctx.channel.id == int(878003511961464883)):
        if ctx.author.bot:
            return None
        else:
            await SeagamiCommandsListening.commands_Listening.in_(ctx)
            await asyncio.sleep(1)
            await ctx.message.delete()
    else:
        embed = discord.Embed(color = 0xff9a9e)
        embed.add_field(name = "```🌷경고```", value = "``해당 명령어는 노래 채널을 이용해 주시기 바랍니다.``", inline = False)
        await ctx.channel.send(embed = embed)


@seagami.command()
async def 퇴장(ctx):
    if (ctx.channel.id == int(878003511961464883)):
        if ctx.author.bot:
            return None
        else:
            await SeagamiCommandsListening.commands_Listening.out_(ctx)
            await asyncio.sleep(1)
            await ctx.message.delete()
    else:
        embed = discord.Embed(color = 0xff9a9e)
        embed.add_field(name = "```🌷경고```", value = "``해당 명령어는 노래 채널을 이용해 주시기 바랍니다.``", inline = False)
        await ctx.channel.send(embed = embed)


@seagami.command()
async def 재생(ctx: discord.Message, url):
    if (ctx.channel.id == int(878003511961464883)):
        if ctx.author.bot:
            return None
        else:
            await SeagamiCommandsListening.commands_Listening.play_(ctx, url)
            await asyncio.sleep(1)
            await ctx.message.delete()
            embed = discord.Embed(color = 0xff9a9e) 
            embed.add_field(name = "```🌷신청하신 노래를 1회 재생 합니다.```", value = "``아래의 버튼을 눌러 🌷일시정지 🌷다시듣기 🌷그만듣기를 사용하실 수 있습니다.``", inline = False)
            buttons = [[Button(label = "일시 정지", style = 1, custom_id = "1"), Button(label = "다시 듣기", style = 3, custom_id = "2"), Button(label = "그만 듣기", style = 4, custom_id = "3")]]
            await ctx.send(embed = embed, components = buttons)
            
            interaction = await seagami.wait_for("button_click", check = lambda inter: inter.custom_id == "1")
            await SeagamiCommandsListening.commands_Listening.pause_(ctx: discord.Message)
            await interaction.send(content = "재생중인 노래를 일시 정지 하였습니다.")
           
            interaction = await seagami.wait_for("button_click", check = lambda inter: inter.custom_id == "2")
            await SeagamiCommandsListening.commands_Listening.resume_(ctx: discord.Message)
            await interaction.send(content = "일시 정지된 노래를 다시 재생합니다.")

            interaction = await seagami.wait_for("button_click", check = lambda inter: inter.custom_id == "3")
            await SeagamiCommandsListening.commands_Listening.stop_(ctx: discord.Message)
            await interaction.send(content = "재생중인 노래를 종료 합니다.")
    else:
        embed = discord.Embed(color = 0xff9a9e)
        embed.add_field(name = "```🌷경고```", value = "``해당 명령어는 노래 채널을 이용해 주시기 바랍니다.``", inline = False)
        await ctx.channel.send(embed = embed)


@seagami.command()
async def 일시정지(ctx):
    if (ctx.channel.id == int(878003511961464883)):
        if ctx.author.bot:
            return None
        else:
            await SeagamiCommandsListening.commands_Listening.pause_(ctx)
            await asyncio.sleep(1)
            await ctx.message.delete()
    else:
        embed = discord.Embed(color = 0xff9a9e)
        embed.add_field(name = "```🌷경고```", value = "``해당 명령어는 노래 채널을 이용해 주시기 바랍니다.``", inline = False)
        await ctx.channel.send(embed = embed)


@seagami.command()
async def 다시듣기(ctx):
    if (ctx.channel.id == int(878003511961464883)):
        if ctx.author.bot:
            return None
        await SeagamiCommandsListening.commands_Listening.resume_(ctx)
        await asyncio.sleep(1)
        await ctx.message.delete()
    else:
        embed = discord.Embed(color = 0xff9a9e)
        embed.add_field(name = "```🌷경고```", value = "``해당 명령어는 노래 채널을 이용해 주시기 바랍니다.``", inline = False)
        await ctx.channel.send(embed = embed)


@seagami.command()
async def 그만듣기(ctx):
    if (ctx.channel.id == int(878003511961464883)):
        if ctx.author.bot:
            return None
        else:
            await SeagamiCommandsListening.commands_Listening.stop_(ctx)
            await asyncio.sleep(1)
            await ctx.message.delete()
    else:
        embed = discord.Embed(color = 0xff9a9e)
        embed.add_field(name = "```🌷경고```", value = "``해당 명령어는 노래 채널을 이용해 주시기 바랍니다.``", inline = False)
        await ctx.channel.send(embed = embed)


@seagami.command()
async def 반복재생(ctx: discord.Message, url):
    if (ctx.channel.id == int(878003511961464883)):
        if ctx.author.bot:
            pass
        else:
            await SeagamiCommandsListening.commands_Listening.replay_(ctx, url)
            await asyncio.sleep(1)
            await ctx.message.delete()
            embed = discord.Embed(color = 0xff9a9e) 
            embed.add_field(name = "```🌷신청하신 노래를 반복 재생 합니다.```", value = "``아래의 버튼을 눌러 🌷일시정지 🌷다시듣기 🌷그만듣기를 사용하실 수 있습니다.``", inline = False)
            buttons = [[Button(label = "일시 정지", style = 1, custom_id = "1"), Button(label = "다시 듣기", style = 3, custom_id = "2"), Button(label = "그만 듣기", style = 4, custom_id = "3")]]
            await ctx.send(embed = embed, components = buttons)
            
            interaction = await seagami.wait_for("button_click", check = lambda inter: inter.custom_id == "1")
            await SeagamiCommandsListening.commands_Listening.pause_(ctx: discord.Message)
            await interaction.send(content = "재생중인 노래를 일시 정지 하였습니다.")
           
            interaction = await seagami.wait_for("button_click", check = lambda inter: inter.custom_id == "2")
            await SeagamiCommandsListening.commands_Listening.resume_(ctx: discord.Message)
            await interaction.send(content = "일시 정지된 노래를 다시 재생합니다.")

            interaction = await seagami.wait_for("button_click", check = lambda inter: inter.custom_id == "3")
            await SeagamiCommandsListening.commands_Listening.stop_(ctx: discord.Message)
            await interaction.send(content = "재생중인 노래를 종료 합니다.")
  
    else:
        embed = discord.Embed(color = 0xff9a9e)
        embed.add_field(name = "```🌷경고```", value = "``해당 명령어는 노래 채널을 이용해 주시기 바랍니다.``", inline = False)
        await ctx.channel.send(embed = embed)


@seagami.command()
async def 검색(ctx, name):
    if (ctx.channel.id == int(882916863779168267)):
        if ctx.author.bot:
            return None
        else:
            await SeagamiCharacter.search_info.info_(ctx, name)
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
                    buttons = [Button(label = "바로가기", style = 5, url = f'https://lostark.game.onstove.com/Profile/Character/{name}', custom_id="Search")]
                    await seagami.get_channel(int(882916863779168267)).send(embed = embed, components = buttons)
            else:
                embed = discord.Embed(color = 0xff9a9e)
                embed.add_field(name = "```🌷로스트아크 점검```", value = "``현재 로스트아크 점검 중 입니다.``", inline = False)
                await seagami.get_channel(int(882916863779168267)).send(embed = embed)
                SeagamiCharacter.code['code'] = '200'          
    else:
        embed = discord.Embed(color = 0xff9a9e)
        embed.add_field(name = "```🌷경고```", value = "``해당 명령어는 검색 채널을 이용해 주시기 바랍니다.``", inline = False)
        await ctx.channel.send(embed = embed)


seagami.run(token)
