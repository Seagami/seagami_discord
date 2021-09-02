import time
import threading
import requests
from bs4 import BeautifulSoup
from time import sleep


a = {'title':'', 'Link':''}
b = {'title':''}


def thread_():
    while True:
        print(time.strftime('%m월 %d일 %H시 %M분'))
        sleep(5)
        b['title'] = a['title']
        try:
            resource = requests.get('https://lostark.game.onstove.com/News/Notice/List')
            if resource.status_code == 200:
                source = resource.text
                soup = BeautifulSoup(source, 'lxml')
                X = soup.find("div", class_="list list--default").find_all("li")[3] 
                A = soup.find_all('span', class_='list__title')[3] 
                B = ("https://lostark.game.onstove.com/" + X.find("a")["href"])
                a['title'] = A.text
                a['Link'] = B
                print('공지사항을 성공적으로 읽었습니다.')
                print(resource.status_code)
        except:
            print('로스트아크 서버 점검 중 입니다.')
            print(resource.status_code)
        sleep(300)


thread = threading.Thread(target = thread_)
thread.start()
