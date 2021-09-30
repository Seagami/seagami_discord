import requests
import re
import Seagami_
from bs4 import BeautifulSoup

class search_c_info:
   async def info_c(ctx, 캐릭터명):
            resource = requests.get(f'https://lostark.game.onstove.com/Profile/Character/{캐릭터명}')
            if resource.status_code == 200:
                Seagami_.code['code'] = '200'
                source = resource.text
                matched_1 = re.search(r'memberNo = (.*?);', source)
                matched_2 = re.search(r'pcId = (.*?);', source)
                matched_3 = re.search(r'worldNo = (.*?);', source)
                memberNo = matched_1.group(0)[12:-2]
                pcId = matched_2.group(0)[8:-2]
                worldNo = matched_3.group(0)[11:-2]
                data = {'memberNo': memberNo, 'worldNo': worldNo, 'pcId': pcId}
                resource_c = requests.post('https://lostark.game.onstove.com/Profile/GetCollection', data)
                source_c = resource_c.content
                soup = BeautifulSoup(source_c, 'lxml')
                heart_count = soup.find('div', id = 'lui-tab1-1')
                Seagami_.heart_counts['heart_'] = heart_count.find('h4').text
                star_count = soup.find('div', id = 'lui-tab1-2')
                Seagami_.star_counts['count'] = star_count.find('h4').text
                heart_1_count = soup.find('div', id = 'lui-tab1-3')
                Seagami_.heart_1_counts['count'] = heart_1_count.find('h4').text
                art_count = soup.find('div', id = 'lui-tab1-4')
                Seagami_.art_counts['count'] = art_count.find('h4').text
                seed_count = soup.find('div', id = 'lui-tab1-5')
                Seagami_.seed_counts['count'] = seed_count.find('h4').text
                adventure_count = soup.find('div', id = 'lui-tab1-6')
                Seagami_.adventure_counts['count'] = adventure_count.find('h4').text
                world_count = soup.find('div', id = 'lui-tab1-7')
                Seagami_.world_counts['count'] = world_count.find('h4').text
                leaf_count = soup.find('div', id = 'lui-tab1-8')
                Seagami_.leaf_counts['count'] = leaf_count.find('h4').text
            else:
                Seagami_.code['code'] = '100'
