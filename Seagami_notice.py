import schedule
import requests
import time
import pickle
from bs4 import BeautifulSoup

def thread_():
    data_notice = {}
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
            with open('noticeData.bin', 'wb') as f:
                pickle.dump(data_notice, f)
    except:
        pass

schedule.every(1000).seconds.do(thread_)

while True: 
    schedule.run_pending() 
    time.sleep(1)
