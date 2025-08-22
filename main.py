import time
import sys,os
import platform

processor_name = platform.processor()

print("Welcome to ???? OS!!!")
print("Codename Bulletfish 25.09 Build 7\nCanary Test.\n")
while True:
    _command = input("root$testdevice>")
    if _command == "time":
        print(time.strftime("%H:%M:%S"))
    
    elif _command == "date":
        print(time.strftime("%Y-%m-%d %H:%M:%S"))
    
    elif _command == "help":
        print("you can execuate date time help exit quit sysinfo")
        
    elif _command == "sysinfo":
        print("root$testdevice\n------\nOS:Codename Bulletfish 25.09 Build 7\nCPU:",processor_name,"\nGPU:Simulator VGA Video Card")
    
    elif _command == "dir":
        for item in os.listdir("./files"):
            print(item)
    
    elif _command == "exit" or _command == "quit":
        sys.exit()
    
    else:
        print("\""+_command+"\" is not an executable command or program.")