from scripts.grades import *
from scripts.classes import *    
from scripts.exams import *
from scripts.helpers.exam_update import *
#from scripts.helpers.schedule_gen import *
from scripts.schedules import *

print("W-utils> Welcome to W-utils. \nType 'help' for a list of commands and '<command> help' for help with a command")
running = True
#main loop
while running:
    update_exams()
    command = input("W-utils> ").lower()
    parts = command.split()

    
    #todo: add help command
    if parts[0] == "exit":
        running = False
    elif parts[0] == "grade":
        grade(parts)
    elif parts[0] == "class":
        classes(parts)
    elif parts[0] == "exam":
        exams(parts)
    elif parts[0] == "schedule":
        schedule(parts)