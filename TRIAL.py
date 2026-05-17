from tkinter import *
import time
import random

class ReflexTesterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Reflex Tester")
        self.root.geometry("400x300")
        self.root.config(bg="#f287c0")
        
        self.game_mode = "Standard"
        self.start_timer = 0
        self.after_id = None       
        self.is_waiting = False    
        
        # Build the interface layout
        self.create_widgets()
        self.show_main_menu()

    def create_widgets(self):
        self.mylbl = Label(
            self.root, 
            text="Reaction Time Test", 
            font=("BankGothic Md BT", 25, "bold"),
            bg="#f287c0", 
            fg="white"
        )
        self.mylbl.place(x=200, y=120, anchor=CENTER)

        self.btn_standard = Button(
            self.root, 
            text="Standard Mode", 
            font=("Mongolian Baiti", 10),
            padx=10, 
            pady=10,
            command=lambda: self.select_mode("Standard")
        )

        self.btn_moving = Button(
            self.root, 
            text="Moving Mode", 
            font=("Mongolian Baiti", 10),
            padx=10, 
            pady=10,
            command=lambda: self.select_mode("Moving")
        )

        self.btn_action = Button(
            self.root, 
            text="", 
            font=("Mongolian Baiti", 10),
            padx=16, 
            pady=10
        )

        self.btn_exit = Button(
            self.root, 
            text="Exit Game", 
            font=("Mongolian Baiti", 10),
            padx=16, 
            pady=10,
            command=self.show_main_menu
        )

    def show_main_menu(self):
        self.root.config(bg="#f287c0")
        self.mylbl.config(text="Reaction Time Test", fg="white", bg="#f287c0")
        
        self.btn_action.place_forget()
        self.btn_exit.place_forget()
        
        self.btn_standard.place(x=120, y=170, anchor=CENTER)
        self.btn_moving.place(x=280, y=170, anchor=CENTER)

    def select_mode(self, mode):
        self.game_mode = mode
        self.btn_standard.place_forget()
        self.btn_moving.place_forget()
        self.start_game_sequence()

    def start_game_sequence(self):
        self.mylbl.config(text="Wait for Green...", fg="white", bg="#c61a2c")
        self.root.config(bg="#c61a2c") 

        self.btn_action.place_forget()
        self.btn_exit.place_forget()
        
        self.is_waiting = True
        self.root.bind("<Button-1>", self.trigger_early_click_penalty)
        
        wait_time = random.randint(2000, 5000)
        self.after_id = self.root.after(wait_time, self.turn_green)

    def turn_green(self):
        self.is_waiting = False
        self.root.unbind("<Button-1>") 
        
        self.root.config(bg="#22874c")  
        self.mylbl.config(text="CLICK NOW!", fg="black", bg="#22874c")
        
        self.btn_action.config(text="HIT ME!", command=self.show_result)
        
        if self.game_mode == "Moving":
            random_x = random.randint(50, 350)
            random_y = random.randint(150, 260)
            self.btn_action.place(x=random_x, y=random_y, anchor=CENTER)
        else:
            self.btn_action.place(x=200, y=170, anchor=CENTER)
            
        self.start_timer = time.time()

    def show_result(self):
        end_timer = time.time()
        reaction_time = round((end_timer - self.start_timer) * 1000)
        
        self.mylbl.config(text=f"Your Time: {reaction_time}ms", fg="white", bg="#f287c0")
        self.root.config(bg="#f287c0")  
        
        self.btn_action.config(text="Try Again?", command=self.start_game_sequence)
        self.btn_action.place(x=130, y=180, anchor=CENTER)
        self.btn_exit.place(x=270, y=180, anchor=CENTER)

    def trigger_early_click_penalty(self, event):
        if self.is_waiting:
            if self.after_id:
                self.root.after_cancel(self.after_id)
                
            self.is_waiting = False
            self.root.unbind("<Button-1>")
            
            self.root.config(bg="#000000")
            self.mylbl.config(text="TOO EARLY! - Penalty", fg="red", bg="#000000")
            
            self.btn_action.config(text="Try Again?", command=self.start_game_sequence)
            self.btn_action.place(x=130, y=180, anchor=CENTER)
            self.btn_exit.place(x=270, y=180, anchor=CENTER)

if __name__ == "__main__":
    main_window = Tk()
    app = ReflexTesterApp(main_window)
    main_window.mainloop()