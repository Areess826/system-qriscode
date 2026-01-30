import qrcode
from tkinter import *
from tkinter import filedialog
import os



def get_code():
    data_var = data.get()
    qr = qrcode.make(str(data_var))
    
    base.loc = filedialog.askdirectory()
    os.chdir(base.loc)
    save_as = name_to_save.get()
    label= Label(base, text="Done", bg="red")
    label.place(x=80, y=150)
    qr.save(f"{save_as}.png")
    


base = Tk()
base.geometry("400x200")
base.title("QR Code Generator")


data = StringVar()
name_to_save = StringVar()

label_1 = Label(base, text="SAVE_AS").place(x=80, y=10)
dataEntry = Entry(textvariable=name_to_save, width="30")
dataEntry.place(x=80,y=30)


label_1 = Label(base, text="INSIDE QRCODE").place(x=80, y=50)

dataEntry = Entry(textvariable=data, width="30")
dataEntry.place(x=80,y=70)



button = Button(base,text="Get Code",command=get_code,width="30",height="2",bg="grey")
button.place(x=80,y=100)

base.mainloop()