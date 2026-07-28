import json

with open("data/schedules_default.json", "r") as f:  #load default schedule from different file to save lines of code in this script
    schedule = json.load(f)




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
   user_input = input("Do you want to use default generation: ").lower()

   if user_input == "yes" or user_input == "y":
       generate_default()
   else:
       generate_custom()