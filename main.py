import time
import sys
from socket import gethostname

print("Welcome to ???? OS!!!")
print("Codename Bulletfish 25.09 Build 3\nCanary Test.\n")
while True:
    _command = input("user$%s>"%gethostname())
    if _command == "time":
        print(time.strftime("%H:%M:%S"))
    
    elif _command == "date":
        print(time.strftime("%Y-%m-%d %H:%M:%S"))
    
    elif _command == "help":
        print("you can execuate date time help exit sysinfo")
        
    elif _command == "sysinfo":
        print("Codename Bulletfish 25.09 Build 3\nCanary Test.\nOpen source software,Please support us!")
    
    elif _command == "exit" or _command == "quit":
        sys.exit("It is now safe to turn off your computer.")
    
    else:
        print("\""+_command+"\" is not an executable command or program.")