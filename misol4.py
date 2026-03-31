import time
from concurrent.futures import ThreadPoolExecutor

words = ['kiyik', 'arra', 'python']

def main(word):
    print('Dastur ishga tushdi...')
    time.sleep(1)
    print('Dastur tugadi')
    
natija = []
start = time.time()
with ThreadPoolExecutor() as executer:
    executer.map(main, [1])
    for i in words:
        if i==i[::-1]:
            natija.append(i)
        
end = time.time()
print(f"Natija: palindrom so'zlar {natija}")
print(f"Dastur {round(end-start, 2)}sekund ishladi")