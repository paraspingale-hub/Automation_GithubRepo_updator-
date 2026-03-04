import datetime
import time

def wait():
    print("Code is in execution mode")
    
    while True:
        now = datetime.datetime.now()
        if now.hour == 18:
            print("Work done")
            break        
        time.sleep(30)

if __name__ == "__main__":
    wait()
