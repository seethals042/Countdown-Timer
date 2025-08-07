import time
def countdown_timer(seconds):
    while seconds:
        mins = seconds//60
        secs = seconds % 60
        timer=f'{mins:02d}:{secs:02d}'
        print(timer,end='\r')
        time.sleep(1)
        seconds -= 1
        print("Time's up!")
user_input = int(input("Enter the countdown time in seconds:"))
countdown_timer(user_input)
