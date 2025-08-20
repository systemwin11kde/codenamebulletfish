import time

print("Welcome to ???? OS!!!")
print("Codename Bulletfish 25.09 Build 1\n")
while True:
    _command = input("user$testdevice>")
    if _command == "time":
        print(time.strftime("%H:%M:%S"))
    
    elif _command == "date":
        print(time.strftime("%Y-%m-%d %H:%M:%S"))
    
    else:
        print("\""+_command+"\" is not an executable command or program.")