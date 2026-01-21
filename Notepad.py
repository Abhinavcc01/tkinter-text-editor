#!/usr/bin/env python
# coding: utf-8

# In[3]:


from tkinter import*
from tkinter import Menu,filedialog,messagebox

window = Tk()
window.title("Notepad")
window.geometry("600x400")

text_area = Text(window, undo=True, wrap='word') 
text_area.pack(fill=BOTH, expand=True)   

def new_file():
    text_area.delete("1.0", END)
    window.title("Newfile")
    
def open_file():
    file = filedialog.askopenfilename(defaultextension=".txt",filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])
    if file:                             
        window.title(file)               
        text_area.delete(1.0, END)      
        with open(file, "r") as f:       
            text_area.insert(1.0, f.read())
            
def save_file():
    file = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text Files","*.txt"),("All Files","*.*")])
    if file:
        with open(file, "w")as f:
            f.write(text_area.get(1.0, END))
        window.title(file)
        
def exit_app():
    if messagebox.askyesno("Do you want to exit"):
        window.destroy()
        
menu = Menu(window)
newitem1 = Menu(menu,tearoff=0)
menu.add_cascade(label="File",menu=newitem1)
newitem1.add_cascade(label="New ", command=new_file)
newitem1.add_separator()
newitem1.add_command(label="Open", command=open_file)
newitem1.add_separator()
newitem1.add_command(label="Save", command=save_file)
newitem1.add_separator()
newitem1.add_command(label="Exit", command=exit_app)


newitem2 = Menu(menu,tearoff=0)
menu.add_cascade(label="Edit", menu=newitem2)
newitem2.add_cascade(label="Cut")
newitem2.add_separator()
newitem2.add_cascade(label="Copy")
newitem2.add_separator()
newitem2.add_cascade(label="Paste")

newitem3 = Menu(menu,tearoff=0)
menu.add_cascade(label="Help", menu=newitem3)
newitem3.add_cascade(label="About")
window.config(menu=menu)




window.mainloop()

