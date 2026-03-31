import time
from concurrent.futures import ThreadPoolExecutor

matn = input("Matn kiriting: ")

def main(matn):
    print('Dastur ishga tushdi...')
    time.sleep(1)
    print('Dastur tugadi')
    
    
new = ""
start = time.time()
with ThreadPoolExecutor() as executer:
    executer.map(main, [1])
    i=0
    while i<len(matn):
        if matn[i]=='e':
            new+='3'
        else:
            new+=matn[i]
        i+=1
            
    
end = time.time()
print(f"Natija: {new}")
print(f"Dastur {round(end-start, 2)}sekund ishladi")