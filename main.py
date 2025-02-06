import tkinter

main = tkinter.Tk()

# makes canvas for the first map
hellMap = tkinter.Canvas(main, bg = "white", height = 800, width = 600)

# character
character = hellMap.create_rectangle(350, 725, 300, 775, fill="red")

# allows it to be displayed on window
hellMap.pack()
<<<<<<< HEAD
main.mainloop()
=======
main.mainloop()
>>>>>>> 7c31fed (test)
