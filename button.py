import tkinter as tk

def say_hello():
    print("hello User!")
  
  
root=tk.Tk()
root.title("Button Example")
root.geometry("300x200")

button=tk.Button(root,text="Click Me",command=say_hello)
button.pack(pady=20)

root.mainloop()

