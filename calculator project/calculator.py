import tkinter as tk

root = tk.Tk()

root.title('my calculator')
root.geometry("350x500")
root.configure(bg="#1e1e2e")
root.resizable(False, False)

display = tk.Entry(
                   root,
                   font=("Arial" , 24),
                   bg="#313244",
                   fg="white",
                   justify="right",
                   border=0
                  )
display.pack(padx=20,pady=30,ipady=20,fill="x")
buttons = [
  ["7","8","9","/"],
    ["4","5","6","*"],
    ["1","2","3","-"],
["C","0","=","+"]
]
frame = tk.Frame(root,bg="#1e1e2e")
frame.pack(pady=10)

def click_button(value):
    if value == "C":
        display.delete(0, tk.END)

    elif value == "=":
        try:
            expression = display.get()
            result = eval(expression)
            display.delete(0, tk.END)
            display.insert(tk.END, str(result))
        except:
            display.delete(0, tk.END)
            display.insert(tk.END, "Error")

    else:
        display.insert(tk.END, value)

for r, row in enumerate(buttons):
    for c, text in enumerate(row):

        color = "#cba6f7" if text in ["/","*","+","-","="]else "#45475a"

        btn = tk.Button(
            frame,
            text=text,
            font=("Arial", 18,"bold"),
            width=4,
            height=2,
            bg=color,
            fg="white",
            activebackground="#f5c2e7",
            border=0,
            command=lambda x=text: click_button(x)


        )

        btn.grid(row=r,column=c,padx=5,pady=5)
root.mainloop()