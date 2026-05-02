import tkinter as tk
from tkinter import messagebox
import random
import string
import time
import threading

class OptimizedMonkeyGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Optimized Monkey Simulator")
        self.root.geometry("600x450")
        self.root.configure(bg="#2c3e50")

        self.base_pool = list(string.ascii_letters + string.digits + " ")
        self.is_running = False

        self.setup_ui()

    def setup_ui(self):
        tk.Label(self.root, text="OPTIMIZED MONKEY SIMULATOR", font=("Helvetica", 18, "bold"), 
                 bg="#2c3e50", fg="#ecf0f1").pack(pady=20)

        input_frame = tk.Frame(self.root, bg="#2c3e50")
        input_frame.pack(pady=10)
        
        tk.Label(input_frame, text="Enter Target:", font=("Helvetica", 12), bg="#2c3e50", fg="#ecf0f1").grid(row=0, column=0, padx=5)
        self.name_entry = tk.Entry(input_frame, font=("Helvetica", 12), width=25)
        self.name_entry.grid(row=0, column=1, padx=5)

        tk.Label(self.root, text="Slow <---> Fast", font=("Helvetica", 10), bg="#2c3e50", fg="#bdc3c7").pack()
        self.speed_slider = tk.Scale(self.root, from_=0.2, to=0.001, resolution=0.001, orient="horizontal", 
                                     length=300, bg="#2c3e50", fg="#ecf0f1", highlightthickness=0)
        self.speed_slider.set(0.05)
        self.speed_slider.pack(pady=5)

        self.start_btn = tk.Button(self.root, text="START SIMULATION", command=self.start_simulation,
                                   bg="#27ae60", fg="white", font=("Helvetica", 12, "bold"))
        self.start_btn.pack(pady=15)

        self.display_label = tk.Label(self.root, text="", font=("Courier", 26, "bold"), 
                                      bg="#34495e", fg="#f1c40f", width=25, height=2)
        self.display_label.pack(pady=10)

        self.stats_label = tk.Label(self.root, text="Attempts: 0 | Time: 0s", 
                                    font=("Helvetica", 10), bg="#2c3e50", fg="#bdc3c7")
        self.stats_label.pack(pady=10)

    def start_simulation(self):
        if self.is_running: return
        target = self.name_entry.get()
        if not target:
            messagebox.showwarning("Warning", "Please enter a string to simulate!")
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
            current_pool = list(self.base_pool)
            if char not in current_pool: current_pool.append(char)

            while True:
                total_attempts += 1
                guess = random.choice(current_pool)
                self.display_label.config(text=final_result + guess)
                self.stats_label.config(text=f"Attempts: {total_attempts} | Time: {time.time() - start_time:.2f}s")
                
                time.sleep(self.speed_slider.get())

                if guess == char:
                    final_result += guess
                    break
                else:
                    current_pool.remove(guess) # The Optimization

        self.is_running = False
        self.start_btn.config(state="normal")
        messagebox.showinfo("Success", f"Target Reached: {final_result}\nTotal Attempts: {total_attempts}")

if __name__ == "__main__":
    root = tk.Tk()
    app = OptimizedMonkeyGUI(root)
    root.mainloop()