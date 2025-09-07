# path of log file
import re
log_file = "application.log"
try:
    with open(log_file,"r") as file:
        print("searching for error")
        
        for line in file:
            if re.search(r"error", line, re.IGNORECASE):
                print(line.strip())
except FileNotFoundError:
    print("log_file not found")
except Exception as e:
    print("unexcepted error : {e}")

