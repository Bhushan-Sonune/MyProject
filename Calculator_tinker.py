# import tinker
from tkinter import *
# GUI interaction
window =Tk()
window.title("Calculator")
window.geometry("500x600")
# adding input
def click(num):
 result=e.get()
 e.delete(0,END)
 e.insert(0,str(result)+str(num))

 
e=Entry(window,width=60,borderwidth=5)
e.place(x=0,y=0)
b1=Button(window,width=12,text="1",height=5,command=lambda:click(1))
b1.place(x=10,y=100)
b1=Button(window,width=12,text="2",height=5,command=lambda:click(2))
b1.place(x=80,y=100)
b1=Button(window,width=12,text="3",height=5,command=lambda:click(3))
b1.place(x=160,y=100)
b1=Button(window,width=12,text="4",height=5,command=lambda:click(4))
b1.place(x=250,y=100)
b1=Button(window,width=12,text="5",height=5,command=lambda:click(5))
b1.place(x=10,y=200)
b1=Button(window,width=12,text="6",height=5,command=lambda:click(6))
b1.place(x=80,y=200)
b1=Button(window,width=12,text="7",height=5,command=lambda:click(7))
b1.place(x=160,y=200)
b1=Button(window,width=12,text="8",height=5,command=lambda:click(8))
b1.place(x=250,y=200)
b1=Button(window,width=12,text="9",height=5,command=lambda:click(9))
b1.place(x=10,y=300)
b1=Button(window,width=12,text="0",height=5,command=lambda:click(0))
b1.place(x=80,y=300)

# Addition operator
def add():
 n1=e.get()
 global math
 math="Addition"
 global i
 i=int(n1)
 e.delete(0,END)
b1=Button(window,width=12,text="+",height=5,command=add)
b1.place(x=160,y=300)

# Subtraction operator
def subb():
 n1=e.get()
 global math
 math="Subtraction"
 global i
 i=int(n1)
 e.delete(0,END)
b1=Button(window,width=12,text="-",height=5,command=subb)
b1.place(x=250,y=300)

# Multiplication operator
def mul():
 n1=e.get()
 global math
 math="Multiplication"
 global i
 i=int(n1)
 e.delete(0,END)
b1=Button(window,width=12,text="*",height=5,command=mul)
b1.place(x=10,y=300)

# Division operator
def div():
 n1=e.get()
 global math
 math="Division"
 global i
 i=int(n1)
 e.delete(0,END)
b1=Button(window,width=12,text="/",height=5,command=div)
b1.place(x=80,y=300)

# Equal operator
def equal():
  n2 = e.get()
  e.delete(0,END)
  if math == "Addition":
   e.insert(0,i + int(n2))
  elif math == "Subtraction":
   e.insert(0,i - int(n2))
  elif math == "Multiplication":
   e.insert(0,i *int(n2))
  elif math == "Division":
   e.insert(0,i / int(n2))
b1=Button(window,width=12,text="Equal",height=5,command=equal)
b1.place(x=80,y=400)

#  operator clear
def clear():
 e.delete(0,END)
b1=Button(window,width=12,text="clear",height=5)
b1.place(x=160,y=400)
# close window
window.mainloop()

