def menu():
    import os
    print("╔" + "═" * 30 + "╗")
    print("║ STUDENT STUDY ASSISTANCE")
    print("╚" + "═" * 30 + "╝")
    nm=os.getlogin()
    print(f"Welcome back, {nm}  \U0001F44B")
    print("________________________________________________")
    print("[1] \U0001F5C2 Manage Notes")
    print("[2] \U0001F310 Fetch Topic Info")
    print("[3] \U0001F916 Ask Doubt to Mentor")
    print("[4] \U0001F4C4 Convert notes to pdf")
    print("[5] \U0001F345 Start Pomodoro Timer")
    print("[6] Exit")

def note_manager_menu():
    print("[1] Create new note")
    print("[2] View a note")
    print("[3] View all notes")
    print("[4] Delete a note")
    print("[5] New subject folder")
    print("[6] Move note to another folder")
    print("[b] Back")
def fetch_topic_menu():
    print("What's next?")
    print("[1] Save as Note")
    print("[2] Covert to Pdf Directly")
    print("[3] Search Another topic")
    print("[b] Back")