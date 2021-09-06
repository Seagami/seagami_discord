import requests
from bs4 import BeautifulSoup

class_info = {'class':''} 
name_ = {'name':''} 
Level_ = {'Level':''} 
expedition_Level = {'expedition':''} 
item_Level = {'item_Level':''} 
ability_battle = {} 
ability_engrave = {} 
code= {'code':''}

class search_info:
    async def info_(ctx, 캐릭터명):
        try: 
            for count_ in range(8):
                del ability_engrave[f'ability_engrave{count_}']
        except:
            name_['name'] = 캐릭터명
            resource = requests.get(f'https://lostark.game.onstove.com/Profile/Character/{캐릭터명}')
            if resource.status_code == 200:
                source = resource.text
                soup = BeautifulSoup(source, 'html.parser')
                try:
                    c_class_info = soup.find('img', class_ = 'profile-character-info__img')
                    class_info_ = c_class_info.attrs['alt']
                    class_info['class'] = class_info_
                    Level_info = soup.find('div', class_='level-info__item')
                    Level = Level_info.text
                    Level_['Level'] = Level
                    expedition_Level_info = soup.find('div', class_='level-info__expedition')
                    expedition = expedition_Level_info.text
                    expedition_Level['expedition'] = expedition
                    item_Level_info = soup.find('div', class_='level-info2__expedition')
                    item_Level_ = item_Level_info
                    item_Level['item_Level'] = item_Level_.text
                    for count_ in range(12):
                        ability_battle_info = soup.find('div', class_ = 'profile-ability-battle').find_all('span')[count_]
                        ability_battle[f'ability_battle{count_}'] = ability_battle_info.text
                    for count in range(8):
                        ability = soup.find('div', class_ = 'profile-ability-engrave').select('span')[count]
                        ability_engrave[f'ability_engrave{count}'] = ability.text
                except:
                    return None
            else:
                code['code'] = '100'
                return None
