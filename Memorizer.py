from tkinter import *
from tkinter.filedialog import *

screen = Tk()
screen.title("Memorizer")
screen.geometry("800x600")

def add_item():
    listbox.insert(END,input_box.get())
    input_box.delete(0,END)






open_button = Button(screen,text="Open",width=15)
open_button.pack(side=LEFT,padx=5,pady=5)

save_button = Button(screen,text="Save",width=15)
save_button.pack(padx=5,pady=5)

del_button = Button(screen,text="Delete",width=15)
del_button.pack(side=RIGHT,padx=5,pady=5)

input_box = Entry(screen,width=45)
input_box.pack(padx=5,pady=5)

add_button = Button(screen,text="Add",width=15)
add_button.pack(padx=5,pady=5)

frame = Frame(screen)
frame.pack(side=RIGHT)

scrollbar = Scrollbar(frame,orient="vertical")
scrollbar.pack(side=RIGHT,fill=Y)

listbox = Listbox(frame,width=70,yscrollcommand=scrollbar.set,bg="red")
scrollbar.config(command=listbox.yview)
for i in range(1,100):
    listbox.insert(END,"LIST" + str (i))
listbox.pack(padx=5,pady=5)




screen.mainloop()