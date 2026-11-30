import time
import threading

def backupdata():
    print("Backup start")
    time.sleep(2)
    print("backup completed")

t=threading.Thread(target=backupdata)
t.start()
t.join()