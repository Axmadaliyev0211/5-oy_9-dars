import time
from threading import Thread


element = [1,2,3,4,5,6,7,8,9,10]

def main():
    print('Dastur ishga tushdi...')
    time.sleep(1)
    print('Dastur tugadi')
    
threades = []
natija = []
start = time.time()
for i in range(len(element)):
    th = Thread(target=main)
    th.start()
    threades.append(th)
    natija.append(element[i]*2)
    
for th in threades:
    th.join()
    
end = time.time()
print(f"Natija: {natija}")
print(f"Dastur {round(end-start, 2)}sekund ishladi")