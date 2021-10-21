import requests
import Seagami_
from bs4 import BeautifulSoup

class search_info:
    async def info_(ctx, 캐릭터명):
        Seagami_.name_['name'] = 캐릭터명
        resource = requests.get(f'https://lostark.game.onstove.com/Profile/Character/{캐릭터명}')
        if resource.status_code == 200:
            Seagami_.code['code'] = '200'
            source = resource.text
            soup = BeautifulSoup(source, 'lxml')
            try:
                c_class_info = soup.find('img', class_ = 'profile-character-info__img')
                class_info_ = c_class_info.attrs['alt']
                Seagami_.class_info['class'] = class_info_
                Level_info = soup.find('div', class_='level-info__item')
                Level = Level_info.text
                Seagami_.Level_['Level'] = Level
                expedition_Level_info = soup.find('div', class_='level-info__expedition')
                expedition = expedition_Level_info.text
                Seagami_.expedition_Level['expedition'] = expedition
                item_Level_info = soup.find('div', class_='level-info2__expedition')
                item_Level_ = item_Level_info
                Seagami_.item_Level['item_Level'] = item_Level_.text
                for count_ in range(8):
                    try:
                        ability = soup.find('div', class_ = 'profile-ability-engrave').select('span')[count_]
                        Seagami_.ability_engrave[f'ability_engrave{count_}'] = ability.text
                    except Exception:
                        continue
                for count in range(12):
                    try:
                        ability_battle_info = soup.find('div', class_ = 'profile-ability-battle').find_all('span')[count]
                        Seagami_.ability_battle[f'ability_battle{count}'] = ability_battle_info.text
                    except Exception:
                        continue
            except:
                pass
        else:
            Seagami_.code['code'] = '100'
