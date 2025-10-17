import dice_logic as diceLogic
from tkinter import*

def main():
    result = 0
    dice = diceLogic.Dice(6)
    
    def action():
        nonlocal result
        result = dice.roll()
        label.config(text=result)
           
    window = Tk()
    window.geometry("220x220")
    window.title("Dice Roller")
    icon = PhotoImage(file="dice.png")
    window.iconphoto(True,icon)

    actionButton = Button(window,text="Roll")
    actionButton.config(command=action)
    actionButton.pack()
    
    label = Label(window,text=result)
    
    label.pack()

    window.mainloop()

    

if __name__ == "__main__":
        main()