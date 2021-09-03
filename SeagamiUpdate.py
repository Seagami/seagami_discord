import threading
import requests
from bs4 import BeautifulSoup
from time import sleep


c = {'title':'', 'Link':''}
d = {'title':''}


def thread_():
    while True:
        sleep(5)
        d['title'] = c['title']
        sleep(86400)
        try:
            resource = requests.get('https://lostark.game.onstove.com/News/GMNote/List')
            if resource.status_code == 200:
                source = resource.text
                soup = BeautifulSoup(source, 'lxml')
                X = soup.find('li', class_='list__item--latest')
                B = ('https://lostark.game.onstove.com/' + X.find('a')['href'])
                c['Link'] = B
            resource_ = requests.get(f'{B}')
            if resource.status_code == 200:
                source_ = resource_.text
                soup = BeautifulSoup(source_, 'lxml')
                A = soup.find('span', class_='article__title')
                c['title'] = A.text
        except:
            print('로스트아크 서버 점검 중 입니다.')
            print(resource.status_code)


thread = threading.Thread(target = thread_)
thread.start()
