import time

count = int(input("Enter the amount of seconds u wanna count to: "))

for x in reversed(range(0, count)):
    print(x)
    time.sleep(1)

print("TIME'S UP!!!")