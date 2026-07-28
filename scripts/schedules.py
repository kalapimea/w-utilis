import json
from scripts.helpers.schedule_gen import *
from scripts.helpers.dates import *

def schedule(command):
    if command[1] == "help":
        print("""schedule generate/gen custom/default """)
    
    elif command[1] == "generate" or command[1] == "gen":
        if len(command) >= 3:
            if command[2] == "custom":
                generate_custom()
            elif command[2] == "default":
                generate_default()
    
    elif command[1] == "show":
        with open("data/schedules.json", "r") as f:
            schedule = json.load(f)

        if len(command) == 3:
            day = command[2]
            
            if day.lower() == "today":
                day = get_current_weekday()
            
            day = day.lower()
            
            if day in ["monday", "tuesday", "wednesday", "thursday", "friday"]:
                for i in range(len(schedule[day])):
                    print(f"{schedule[day][i]["class"]} from {schedule[day][i]["start"]} to {schedule[day][i]["end"]}")
        
        elif len(command) >= 4:
            day = command[2]
            class_number = int(command[3]) - 1

            if day.lower() == "today":
                day = get_current_weekday()

            day = day.lower()

            if day in ["monday", "tuesday", "wednesday", "thursday", "friday"]:
                if len(schedule[day]) >= class_number:
                    print(f"{schedule[day][class_number]["class"]} from {schedule[day][class_number]["start"]} to {schedule[day][class_number]["end"]}")