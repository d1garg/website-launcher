import webbrowser
from tkinter import *

root=Tk()
root.title('WEBSITE LAUNCHER')
def googl():
    webbrowser.open('google.com')
def yt():
        webbrowser.open('youtube.com')
def chatg():
    webbrowser.open('chatgpt.com')

def instag():
    webbrowser.open('instagram.com')


def butto():
    name=Label(root,text='Name')
    phone=Label(root,text='URL')
    name.grid(row=5,column=0)
    phone.grid(row=5,column=1)
    global namevalue
    namevalue=StringVar()
    global phonevalue
    phonevalue=StringVar()
    nameentry=Entry(root,textvariable=namevalue)
    phoneentry=Entry(root,textvariable=phonevalue)
    nameentry.grid(row=6,column=0)
    phoneentry.grid(row=6,column=1)
    sub=Button(root,text='SUBMIT',command=add)
    sub.grid(row=9,column=9)


def add():
    website_name = namevalue.get()
    website_url = phonevalue.get()

    dg = Button(
        root,
        text=website_name,
        font='algerian 13',
        command=lambda url=website_url: webbrowser.open(url)
    )
    dg.grid()
    
root.geometry('500x400')
google=Button(root,text='GOOGLE',font='algerian 13',command=googl)
google.grid(row=0,column=1)
youtube=Button(root,text='YOUTUBE',font='algerian 13',command=yt)
youtube.grid(row=0,column=2,padx=7)
chat=Button(root,text='CHAT GPT',font='algerian 13',command=chatg)
chat.grid(row=0,column=3)
insta=Button(root,text='INSTAGRAM',font='algerian 13',command=instag)
insta.grid(row=1,column=1,pady=7,padx=7)
but=Button(root,text='ADD NEW WEBSITE',font='regular 10',command=butto)
but.grid(row=7)
root.mainloop()

