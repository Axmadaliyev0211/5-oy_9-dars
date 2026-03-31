from concurrent.futures import ThreadPoolExecutor
import time


n=int(input('n ni kirirting: '))
def main(n):
    print("Dastur ishga tushdi...")
    time.sleep(1)
    print("Dastur tugadi")
    
start = time.time()

with ThreadPoolExecutor() as executer:
    executer.map(main, [1])
    raqamlar = list(executer.map(int, str(n)))
    yegindi = sum(raqamlar)
    
end = time.time()

print(f"Raqamlar yegindisi: {yegindi}")
print(f"Dastur {round(end-start, 2)}sekund ishladi")
    

    
    
    