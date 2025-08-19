from tkinter import *
from tkinter import messagebox

root = Tk()
root.geometry('600x600')
root.title('Interest Calculator')

def topwin():
    top = Toplevel(root)
    top.title('Interest Calculator')
    top.geometry('600x600')
    label = Label(top, text='Enter the principle: ')
    label1 = Label(top, text='Enter the rate(without the percent symbol): ')
    label2 = Label(top, text='Enter the time period(in years):')

    label.place(x=100, y=50)
    label1.place(x=100, y=80)
    label2.place(x=100, y=110)

    entry = Entry(top)
    entry1 = Entry(top)
    entry2 = Entry(top)

    entry.place(x=400, y=50)
    entry1.place(x=400, y=80)
    entry2.place(x=400, y=110)


    def calculate():
            Principle=entry.get()
            Rate=entry1.get()
            Time=entry2.get()
            SimpleInterest = float(Principle)*float(Rate)*float(Time)*0.01

            third = Toplevel(top)
            third.title('The calculated interest.')
            third.geometry('300x300')
            label3 = Label(third, text=f'The calculated simple interest is: {SimpleInterest}')
            label3.place(x=20, y=150)


    button = Button(top, text='Calculate', command=calculate, bg = 'Brown', fg = 'White')
    button.place(x=240, y=120)


def message():
    msgbox = messagebox.showinfo('Alert!', 'Do you want to calculate this?')
    if msgbox == 'ok':
        topwin()

button = Button(text='Convert!', command = message)
button.place(x=300, y=300)

root.mainloop()