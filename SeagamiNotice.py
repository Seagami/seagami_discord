import threading
import requests
import pickle
from bs4 import BeautifulSoup
from time import sleep

data_notice = {'title':'', 'Link':''}

def thread_():
    while True:
        sleep(5)
        try:
            resource = requests.get('https://lostark.game.onstove.com/News/Notice/List')
            if resource.status_code == 200:
                source = resource.text
                soup = BeautifulSoup(source, 'lxml')
                X = soup.find("div", class_="list list--default").find_all("li")[3] 
                A = soup.find_all('span', class_='list__title')[3] 
                B = ("https://lostark.game.onstove.com/" + X.find("a")["href"])
                data_notice['title'] = A.text
                data_notice['Link'] = B
                with open('data_notice_after.bin', 'wb') as f:
                    pickle.dump(data_notice, f)
        except:
            pass
        sleep(300)

thread = threading.Thread(target = thread_)
thread.start()
