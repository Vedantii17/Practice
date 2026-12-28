# import threading
# import time

# def download_file(name):
#     print(f"[Thread] Starting {name}...")
#     time.sleep(2)   # Blocking wait (simulates download)
#     print(f"[Thread] Finished {name}!")

# # Take input from user
# t1_name = input("Enter Task 1 name: ")
# t2_name = input("Enter Task 2 name: ")

# start = time.time()

# # Create two threads
# thread1 = threading.Thread(target=download_file, args=(t1_name,))
# thread2 = threading.Thread(target=download_file, args=(t2_name,))

# # Start both threads
# thread1.start()
# thread2.start()

# # Wait for both to finish
# thread1.join()
# thread2.join()

# print(f"Total time: {time.time() - start:.2f} seconds")

# import threading
# import time

# def process_task(task_name):
#     print(f"Started: {task_name}")
#     time.sleep(2)   # Simulates waiting (e.g., payment/API/file)
#     print(f"Completed: {task_name}")

# n = int(input("How many tasks to process? "))
# threads = []

# for i in range(n):
#     name = input(f"Enter task {i + 1} name: ")
#     t = threading.Thread(target=process_task, args=(name,))
#     threads.append(t)
#     t.start()

# # Wait for every thread to finish
# for t in threads:
#     t.join()

# print("All tasks completed!")

# import threading
# import time
# class 
# def Bank(self,balance):
#     self.balance=0


