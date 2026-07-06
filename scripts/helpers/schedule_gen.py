import json

schedule = {
    "monday": ["math", "chemistry", "history", "history"],
    "tuesday": ["pe", "religion", "finnish", "english"],
    "wednesday": ["swedish", "physics", "physics", "chemistry"],
    "thursday": ["history", "finnish", "finnish", "math"],
    "friday": ["math", "math", "history", "pe"]
}



def config_custom():
    schedule = {
        "monday": [],
        "tuesday": [],
        "wednesday": [],
        "thursday": [],
        "friday": []
    }
    
    for day in schedule:
        amount = int(input("how many classes do you have on {day}: "))

    for i in range(amount):
        schedule[day].append(input(f"class {i+1}: "))

    with open("data/schedules.json", "w") as f:
        json.dump(schedule, f, indent=4)

    print("succesfully generated!")


def config_default():
    schedule = {
        "monday": ["math", "chemistry", "history", "history"],
        "tuesday": ["pe", "religion", "finnish", "english"],
        "wednesday": ["swedish", "physics", "physics", "chemistry"],
        "thursday": ["history", "finnish", "finnish", "math"],
        "friday": ["math", "math", "history", "pe"]
    }

    with open("data/schedules.json", "w") as f:
        json.dump(schedule, f, indent=4)

    print("succesfully generated defaults!")


if input("do you want a custom config (add your own classes): ").lower() == "yes":
    config_custom()
else:
    config_default()

if __name__ == "__main__":
    
    if input("do you want a custom config (add your own classes): ").lower() == "yes":
        config_custom()
    else:
        config_default()