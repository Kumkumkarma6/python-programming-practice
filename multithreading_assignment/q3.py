'''
Q3. Execute multiple tasks

Create three functions:
- download_file() – prints Downloading file.
- play_music() – prints Playing music.
- send_email() – prints Sending email.
Execute all three functions using separate threads.


'''
from threading import Thread

def download_file():
    print("downloading file")
def play_music():
    print("playing music")
def send_email():
    print("send email")



t1 = Thread(target=download_file)
t2 = Thread(target=play_music)
t3 = Thread(target=send_email)

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

print("all task complited")