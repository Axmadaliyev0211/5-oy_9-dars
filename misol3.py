import time
from concurrent.futures import ThreadPoolExecutor


scores = [60,65,70,80,90,100,75]
def main(n):
    print('Dastur ishga tushdi...')
    time.sleep(2)
    print('Dastur tugadi')
    

natija = []
start = time.time()
with ThreadPoolExecutor() as executer:
    executer.map(main, [1])
    for i in scores:
        if i>=75:
            natija.append(i)
    
end = time.time()
print(f"Natija: {natija}")
print(f"Dastur {round(end-start, 2)}sekund ishladi")