# Infinite Monkey Simulator

A Python-based graphical simulation of the **Infinite Monkey Theorem**. This project visualizes the probability of a random agent typing a specific string of characters through two different logic models.

## 📌 About the Theorem
The **Infinite Monkey Theorem** states that a monkey hitting keys at random on a typewriter keyboard for an infinite amount of time will almost surely type any given text, such as the complete works of William Shakespeare.

## 🚀 Features
- **Real-time Visualization:** Watch the "monkey" guess each character live.
- **Speed Control:** Adjustable slider to slow down for observation or speed up for results.
- **Two Simulation Modes:**
    - **Optimized (Finite):** Incorrect guesses are removed from the character pool for the current character, ensuring a result in a finite number of steps.
    - **Real (Infinite):** Pure random probability. Characters are never removed, simulating the true difficulty of the theorem.

## 📂 Project Structure
- `InfiniteMonkey.py`: The optimized version (Guaranteed success via elimination).
- `RealInfiniteMonkey.py`: The true probability version (Pure random).

## 🛠️ Requirements
- Python 3.x
- `tkinter` (Included in most Python installations)

## ⚙️ Installation
1. Clone the repository:
   ```bash
   git clone [https://github.com/yourusername/infinite-monkey-sim.git](https://github.com/yourusername/infinite-monkey-sim.git)