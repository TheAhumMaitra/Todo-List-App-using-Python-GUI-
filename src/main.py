from tkinter import * #from tkinter import all
import os #import os module
import sys #import sys module
app = Tk()  # main app

# This function can get temp path for the 'icon.ico' file
def icon_file(file):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, file)
# set icon of this app
icon_path = icon_file('icon.ico')
app.iconbitmap(icon_path)

app.title("Simple Todo List App") #app title
app.geometry("500x700") #set geometry to '500 x 700; : width x height

# widgets

# background color
app.config(bg="black")  # set background color to black

# brand text
brand = Label(app, #main app
              text="Todo's", #text
              font=("Arial", 20, 'bold'), #font is 'Arial' and size is 20 and bold
              fg="white", #font color  is white
              bg="black", #background is black
              relief=RAISED, #relif is RAISED (border style)
              bd="10", #border width is 10
              padx="10", #padding in x-axis is 10
              pady="10" #padding in y-axis is 10
              )
# pack the brand text
brand.pack(padx="10", #padding in x-axis is 10
           pady="10") #padding in y-axis is 10
# add task text input filed
add = Entry(app, #master is 'app'
            font=("Verdana", 20, 'bold'), #font is 'Verdana' and size is 20 and bold text
            fg="purple", #font color is purple
            bg="white") #background is white
# pack the input filed for the task
add.pack(padx="10",  #padding in x-axis is 10
         pady="10") #padding in y-axis is 10
# x variable for store the value of checkbutton (task completed oor not)
x = IntVar() # x is set to an IntVar()

#delete task function
def delete_task(widget): #delceraed 'delete_task' function with one argument - 'widget'
    if x.get() == 1: # if we got 1 [it means user clicked the checkbutton {task completed}] from the 'IntVar()'
        widget.destroy() #then delete the widget

#show task as a checkbutton
def show_task(): #show task button declared

    #our task as a checkbutton
    task = Checkbutton(app, #master is app
                        text=f"{add.get()}", #we are trying to get the text from the input filed
                        font=("Arial", 20, 'bold'), #font is 'Arial' and font size is 20 and bold
                        fg="white", #text color is set to be white
                        bg="black", #background is black
                        relief=RAISED, #border style is 'RAISED'
                        bd="10", #Border width is set to be 10
                        variable=x, #variable x - transfer the INT ( 0 -  not clicked , 1 - clucked ) to x
                        command=lambda: delete_task(task) #set command to call a function and passing task to it's argument and this is a lambda function
                        )
    # pack our task (show task as checkbutton)
    task.pack(padx="10", #padding in x-axis is 10
               pady="10")#padding in y-axis is 10
    add.delete(0, END) #delete the default user typed text from the user filed

#submit the task
def add_task(): #declaered 'add_task' function
    submit = Button(app, #submit is a button to submit the user''s task (text) from the input filed and master is app
                    text="Add task", #text is 'Add task' for this button
                    font=("Verdana", 20, 'bold'), #font is 'Verdana' and font size is 20 and text is bold
                    fg="white", #text color is white
                    bg="blue", #background od this button is blue
                    relief=SOLID, #relid or the border style is 'SOLID'
                    bd="10", #border width is 10
                    padx="10", #padding in x-axis is 10
                    pady="10",#padding in y-axis is 10
                    command=show_task #commond is set to call 'show_task' function
                    )
    # pack the add task button or submit button
    submit.pack()


# add task button
add_task = Button(app,
                  text="Add task",
                  font=("Verdana", 20, 'bold'),
                  fg="white",
                  bg="blue",
                  relief=SOLID,
                  bd="10",
                  padx="10",
                  pady="10",
                  command=show_task
                  )
add_task.pack(padx="10", #padding in x-axis is 10
              pady="10") #padding in y-axis is 10
# loop the app
app.mainloop()
