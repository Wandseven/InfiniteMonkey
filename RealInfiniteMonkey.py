import tkinter as tk
from tkinter import messagebox
import random
import string
import time
import threading

class RealInfiniteMonkeyGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Real Infinite Monkey Simulator")
        self.root.geometry("600x450")
        self.root.configure(bg="#1a1a1a")

        self.pool = list(string.ascii_letters + string.digits + " ")
        self.is_running = False

        self.setup_ui()

    def setup_ui(self):
        tk.Label(self.root, text="REAL INFINITE MONKEY", font=("Courier", 18, "bold"), 
                 bg="#1a1a1a", fg="#00ff00").pack(pady=20)

        input_frame = tk.Frame(self.root, bg="#1a1a1a")
        input_frame.pack(pady=10)
        
        tk.Label(input_frame, text="Enter Target:", font=("Courier", 12), bg="#1a1a1a", fg="#00ff00").grid(row=0, column=0, padx=5)
        self.name_entry = tk.Entry(input_frame, font=("Courier", 12), width=25, bg="#333", fg="white")
        self.name_entry.grid(row=0, column=1, padx=5)

        tk.Label(self.root, text="Slow <---> Fast", font=("Courier", 10), bg="#1a1a1a", fg="#00ff00").pack()
        self.speed_slider = tk.Scale(self.root, from_=0.2, to=0.001, resolution=0.001, orient="horizontal", 
                                     length=300, bg="#1a1a1a", fg="#00ff00", highlightthickness=0)
        self.speed_slider.set(0.05)
        self.speed_slider.pack(pady=5)

        self.start_btn = tk.Button(self.root, text="START TYPING", command=self.start_simulation,
                                   bg="#00ff00", fg="black", font=("Courier", 12, "bold"))
        self.start_btn.pack(pady=15)

        self.display_label = tk.Label(self.root, text="", font=("Courier", 26, "bold"), 
                                      bg="#000", fg="#00ff00", width=25, height=2)
        self.display_label.pack(pady=10)

        self.stats_label = tk.Label(self.root, text="Attempts: 0 | Time: 0s", 
                                    font=("Courier", 10), bg="#1a1a1a", fg="#00ff00")
        self.stats_label.pack(pady=10)

    def start_simulation(self):
        if self.is_running: return
        target = self.name_entry.get()
        if not target:
            messagebox.showwarning("Warning", "The monkey needs a target!")
            return

        self.is_running = True
        self.start_btn.config(state="disabled")
        thread = threading.Thread(target=self.run_logic, args=(target,))
        thread.daemon = True
        thread.start()

    def run_logic(self, target):
        total_attempts = 0
        start_time = time.time()
        final_result = ""

        for char in target:
            if char not in self.pool: self.pool.append(char)

            while True:
                total_attempts += 1
                guess = random.choice(self.pool)
                
                self.display_label.config(text=final_result + guess)
                self.stats_label.config(text=f"Attempts: {total_attempts} | Time: {time.time() - start_time:.2f}s")
                
                time.sleep(self.speed_slider.get())

                if guess == char:
                    final_result += guess
                    self.display_label.config(fg="#3498db")
                    time.sleep(0.1)
                    self.display_label.config(fg="#00ff00")
                    break

        self.is_running = False
        self.start_btn.config(state="normal")
        messagebox.showinfo("Finished", f"The monkey finished typing: {final_result}\nTotal Attempts: {total_attempts}")

if __name__ == "__main__":
    root = tk.Tk()
    app = RealInfiniteMonkeyGUI(root)
    root.mainloop()