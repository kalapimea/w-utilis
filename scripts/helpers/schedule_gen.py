import json

schedule = {
    "monday": [
        {
            "class": "math",
            "start": "08:15",
            "end": "09:30"
        },
        {
            "class": "english",
            "start": "09:45",
            "end": "11:00"
        },
        {
            "class": "physics",
            "start": "11:30",
            "end": "12:45"
        },
        {
            "class": "swedish",
            "start": "13:00",
            "end": "14:15"
        }
    ],
    "tuesday": [
        {
            "class": "chemistry",
            "start": "08:15",
            "end": "09:30"
        },
        {
            "class": "history",
            "start": "09:45",
            "end": "11:00"
        },
        {
            "class": "biology",
            "start": "11:30",
            "end": "12:45"
        },
        {
            "class": "german",
            "start": "13:00",
            "end": "14:15"
        }
    ],
    "wednesday": [
        {
            "class": "finnish",
            "start": "08:15",
            "end": "09:30"
        },
        {
            "class": "geography",
            "start": "09:45",
            "end": "11:00"
        },
        {
            "class": "religion",
            "start": "11:30",
            "end": "12:45"
        },
        {
            "class": "math",
            "start": "13:00",
            "end": "14:15"
        }
    ],
    "thursday": [
        {
            "class": "english",
            "start": "08:15",
            "end": "09:30"
        },
        {
            "class": "physics",
            "start": "09:45",
            "end": "11:00"
        },
        {
            "class": "chemistry",
            "start": "11:30",
            "end": "12:45"
        },
        {
            "class": "health-education",
            "start": "13:00",
            "end": "14:15"
        }
    ],
    "friday": [
        {
            "class": "history",
            "start": "08:15",
            "end": "09:30"
        },
        {
            "class": "biology",
            "start": "09:45",
            "end": "11:00"
        },
        {
            "class": "finnish",
            "start": "11:30",
            "end": "12:45"
        },
        {
            "class": "geography",
            "start": "13:00",
            "end": "14:15"
        }
    ]
}




def generate_default():
    with open("data/schedules.json", "w") as f:
        json.dump(schedule, f, indent=4)
    print("Succesfully generated default!")

def generate_custom():
    schedule = {
        "monday": [],
        "tuesday": [],
        "wednesday": [],
        "thursday": [],
        "friday": []
    }

    for day in schedule:
        for i in range(int(input(f"How many classes do you have on {day}: "))):
            class_entry = {
                "class": input(f"What is class number {i+1} of {day}: "),
                "start": input(f"When does the class start (HH:MM): "),
                "end": input(f"When does it end (HH:MM): ")
            }
            schedule[day].append(class_entry)
    
    with open("data/schedules.json", "w") as f:
        json.dump(schedule, f, indent=4)
    
    print("Succesfully generated custom config!")


if __name__ == "__main__":
    if input("Do you want to use default generation?: ").lower in ("yes", "y"):
        generate_default()
    else:
        generate_custom()