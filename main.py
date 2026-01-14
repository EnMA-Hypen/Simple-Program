import math
import time

def num(x,y):
  if x == y:
    print("Number is the same")
  else:
    print('Number is not the same')

count = 0
while count < 7:
  print(count)
  count += 1
  time.sleep(2)
num(3,4)
