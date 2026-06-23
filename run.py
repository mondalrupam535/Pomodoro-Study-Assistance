def note_manager_run():
    from menu import note_manager_menu
    import func
    print("── 📁 Notes Manager ──────────────────────────────")
    path=func.show_folders()
    while True:
        note_manager_menu()
        c=input("Enter your choice->>")
        match c:
            case "1":
                func.create_new_note(path)
            case "2":
                func.view_a_note(path)
            case "3":
                func.view_all_notes(path)
            case "4":
                func.delete_a_note(path)
            case "5":
                path=func.make_folder(path)
            case "6":
                func.move_notes(path)
            case "b":
                break
            case _:
                print("Invalid Choice.....")
    print("___________________________________________________________")


def fetch_topic_run():
    from menu import fetch_topic_menu
    import func
    print("── 🌐 Notes Manager ──────────────────────────────")
    while True:
        f=False
        dta=func.wikepedia()
        while True:
            fetch_topic_menu()
            c=input("Enter your choice:")
            match c:
                case "1":
                    print("Please Navigate to the folder where to save....")
                    func.save_as_note(dta)
                case "2":
                    func.convert_to_pdf_directly(dta)
                case "3":
                    break
                case "b":
                    f=True
                    break
                case _:
                    print("Invalid input..........")
        if f==True:
            break

def convert_notes_pdf_run():
    import func,os
    print("── 📄 PDF Converter ──────────────────────────────")
    print("Please Navigate to the place where all files are located.....")
    path=func.navigate()
    os.chdir(path)
    l=os.listdir(path)
    c=1
    print("📁 Your files are......")
    for i in l:
        if(os.path.isfile(i)):
            print(f"[{c}]. {i}")
            c+=1
    nm=input("Enter the file name for conversion->>>")
    inp=os.path.join(path,f"{nm}.txt")
    if os.path.exists(inp):
        print("navigate to where you want to store....")
        path=func.navigate()
        nm=input("Enter the file name you want to save as->>>")
        oup=os.path.join(path,f"{nm}.pdf")
        func.pdf_converter(inp,oup)
        print("PDF converted and saved successfully..........")
    else:
        print("File doesen't exist...")
    print("___________________________________________________________")

def ask_doubt_to_mentor_run():
    print("── \U0001F916 AI Mentor ──────────────────────────────")
    from func import ai_response
    ai_response()
def pomodoro_run():
    print("── ⏱️ Pomodoro ──────────────────────────────")
    from func import pomodoro
    pomodoro()