import time
import string
from concurrent.futures import ThreadPoolExecutor


names = ['ali', 'vali', 'sobir']

def main(name):
    print('Dastur ishga tushdi...')
    time.sleep(2)
    print('Dastur tugadi')
    

namesK=[]
start = time.time()
with ThreadPoolExecutor() as executer:
    executer.map(main, [1])
    for i in names:
        namesK.append(i.title())
        
end = time.time()
print(f"Natija: {namesK}")
print(f"Dastur {round(end-start, 2)}sekund ishladi")