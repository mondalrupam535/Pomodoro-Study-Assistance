from menu import menu
import run
while True:
    menu()
    c=input("Enter your Choice->>>>")
    match c:
        case "1":
            run.note_manager_run()
        case "2":
            run.fetch_topic_run()
        case "3":
            run.ask_doubt_to_mentor_run()
        case "4":
            run.convert_notes_pdf_run()
        case "5":
            run.pomodoro_run()
        case "6":
            break
        case _:
            print("Invalid Input.....")
print("_______________________________________________________________")
print("Thanks For using Student Study Assistance 😊")
print("                                  -Built by Rupam")