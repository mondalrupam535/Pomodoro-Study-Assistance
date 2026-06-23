def navigate():
    import os
    path=os.path.expanduser("~")
    lst=[]
    while True:
        nm=input("Enter the place name or [b] to go back or [c] to cancel explore or [s] to show files/folders->>>")
        if nm.lower()!="b" and nm.lower()!="c" and nm.lower()!="s":
            chkpath=os.path.join(path,nm)
            if(os.path.exists(chkpath) and os.path.isdir(chkpath)):
                path=chkpath
                print(f"You are inside [{nm}].....")
                lst.append(nm)
            else:
                print("Path dosen't exist..........")
        elif nm.lower()=="c":
            break
        elif nm.lower()=="s":
            l=os.listdir(path)
            if len(l)==0:
                print("Empty directory.......")
            else:
                for idx,e in enumerate(l,start=1):
                    print(f"{idx}. {e}")
        else:
            if(len(lst)==0):
                print("You are not in any Directory.....")
            elif(len(lst)==1):
                print("Can't go back........")
            else:
                path=path.replace(lst[-1],"")
                lst.pop()
                print(f"you are now in [{lst[-1]}].......")
    path=path.rstrip("\\/")
    return path

def show_folders():
    import os
    path=navigate()
    dta=os.listdir(path)
    folderdata=[]
    for i in dta:
        if os.path.isdir(i):
            folderdata.append(i)
    print("Your Subject Folders:")
    if len(folderdata)==0:
        print("No folder exists.....")
    else:
        for i in folderdata:
                print("\U0001F4C1 ",i)
    print("____________________________________________________________")
    return path
def create_new_note(path):
    import os
    import time
    os.chdir(path)
    n=input("Enter the file name->>>")
    try:
        open(f"{n}.txt","x")
        print("Note created successfully",end="")
        time.sleep(0.5)
        print("........")
    except:
        print("File already exists.....")
    input("Press Enter to go to menu...")
def view_a_note(path):
    import os
    os.chdir(path)
    nm=input("Enter file name->>>")
    try:
        f=open(f"{nm}.txt","r")
        print("The file contents are:")
        print("\n")
        print(f.read())
    except:
        print("File doesen't exist....")
    input("Press Enter to go to menu...")
def view_all_notes(path):
    import os
    l=os.listdir(path)
    if len(l)==0:
        print("No notes are present.......")
    else:
        for idx,e in enumerate(l,start=1):
            print(f"{idx}. {e}")
    input("Press Enter to go to menu...")
def delete_a_note(path):
    import os
    nm=input("Enter the file name you want to remove:")
    ndir=os.path.join(path,nm)
    if(os.path.exists(ndir)):
        c=input("Confirm you want to delete a note type [yes] or [no]->>>")
        if(c.lower()=="yes"):
            os.remove(ndir)
            print("Folder deleted successfully.....")
        elif(c.lower()=="no"):
            pass
        else:
            print("Invalid Choice.....")
    else:
        print("File doesen't exist....")
    input("Press Enter to go to menu...")
def make_folder(path):
    import os
    nm=input("Enter the folder name->>>")
    os.chdir(path)
    os.mkdir(nm)
    print("Folder created successfully....")
    path=os.path.join(path,nm)
    print(f"You are now inside [{nm}]")
    return path
def move_notes(path):
    import os,shutil
    print("Enter the folder Directory where you want to move......")
    nv=navigate()
    fn=input("Enter the file name you want to move->>>")
    fp=os.path.join(path,fn)
    if(os.path.exists(fp) and os.path.exists(nv)):
        shutil.move(fp,nv)
        print("File moved successfully.....")
    else:
        print("File or path doesnot exist....")
    input("Press Enter to go to menu...")

def save_as_note(text):
    import os
    path=navigate()
    os.chdir(path)
    name=input("Enter the file name->>>")
    f=open(f"{name}.txt","a")
    f.write(text)
    f.write("\n")
    print("Saved Successfully........")

def wikepedia():
    import requests
    import time
    topic=input("Enter your topic to learn about->>>>")
    print("🔍 Searching Wikipedia",end="")
    time.sleep(0.2)
    print("..........")
    print("\n")
    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{topic.replace(" ","_")}"

    headers = {
        "User-Agent": "StudyAssistant/1.0 (user@student.com)"
    }

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        data = response.json()
        print(f"Title:📖 {data["title"]}")
        print("____________________________________________________________________")
        print(data["extract"])
    elif response.status_code == 404:
        print(f"Topic '{topic}' not found.")
    else:
        print(f"Error: {response.status_code}")
    print("____________________________________________________________________")
    return data["extract"]

def pdf_converter(input_txt_path, output_pdf_path):
    from fpdf import FPDF
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)

    with open(input_txt_path, "r", encoding="utf-8") as f:
        for line in f:
            pdf.multi_cell(0, 10, line.strip())

    pdf.output(output_pdf_path)
    print(f"PDF saved to {output_pdf_path}")
    input("Press Enter to go to menu...")


def convert_to_pdf_directly(text):
    import os
    f=open("test.txt","w")
    f.write(text)
    f.close()
    print("Navigate to the path where you want to save........")
    path=navigate()
    nm=input("Enter the file name you want to save as->>>")
    np=os.path.join(path,f"{nm}.pdf")
    pdf_converter("test.txt",np)
    os.remove("test.txt")

def ai_response():
    while True:
        from openai import OpenAI
        import os
        question=input("👨 Enter your Question or [b] to go back->>>>")
        if question.lower()=="b":
            break
        else:
            print("_____________________________________________________________________________________________")
            client = OpenAI(
                api_key="Enter your api key here",
                base_url="https://api.groq.com/openai/v1",
            )

            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",         
                messages=[
                    {"role": "user", "content": question+" Give in 10 lines"}
                ]
            )

            s=response.choices[0].message.content
            print("\n")
            print("\U0001F916 ",s)

def pomodoro():
    import time,winsound
    t=time.localtime()
    d=time.strftime("%I:%M %p",t)
    print("The Current Time is:",d)
    sub_list=[]
    while True:
        ps=input("Type [Start] to start or [Stop] the pomodoro timer of 25 minutes->>")
        if ps.lower()=="start":
            for i in range(4):
                s=input("Enter the Subject you want to study->>>")
                sub_list.append(s)
                print("____________ COUNT DOWN BEGINS ________________")
                for i in range(1,26):
                    time.sleep(10)
                    print(f"⏰ {i} - Minutes passed...")
                print("Times up...............")
                for i in range(5):
                    winsound.Beep(1000,500)
        elif ps.lower()=="stop":
            break
        else:
            print("Wrong input............")
    print("Today you have studied........")
    for idx,e in enumerate(sub_list,start=1):
        print(f"[{idx}] {e}")
    input("Press Enter to go to menu...")