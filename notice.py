import schedule
import requests
import time
import pickle
from bs4 import BeautifulSoup

def thread_():
    noticeData = {}
    try:
        resource = requests.get('https://lostark.game.onstove.com/News/Notice/List')
        if resource.status_code == 200:
            source = resource.text
            soup = BeautifulSoup(source, 'lxml')
            X = soup.find("div", class_="list list--default").find_all("li")[4] 
            A = soup.find_all('span', class_='list__title')[4] 
            B = ("https://lostark.game.onstove.com/" + X.find("a")["href"])
            noticeData['title'] = A.text
            noticeData['Link'] = B
            with open('noticeData.bin', 'wb') as f:
                pickle.dump(noticeData, f)
    except:
        pass

schedule.every(1000).seconds.do(thread_)

while True: 
    schedule.run_pending() 
    time.sleep(1)
