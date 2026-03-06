import tkinter as tk
from tkinter import messagebox
import pandas as pd
import os

# Result file
file_name = "quiz_results.xlsx"

# Sample Quiz Questions
quiz_data = [
    {"question": "What is the capital of India?", "options": ["Delhi", "Mumbai", "Kolkata", "Chennai"], "answer": "Delhi"},
    {"question": "Which language is used for web apps?", "options": ["Python", "JavaScript", "C++", "All of these"], "answer": "All of these"},
    {"question": "What is 2 + 2 * 2?", "options": ["6", "8", "4", "2"], "answer": "6"},
    {"question": "Who is known as the Father of Computers?", "options": ["Charles Babbage", "Alan Turing", "Newton", "Edison"], "answer": "Charles Babbage"},
]

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Quiz App")
        self.root.attributes('-fullscreen', True)  # Fullscreen
        self.root.protocol("WM_DELETE_WINDOW", self.disable_event)  # Prevent closing

        # Student info
        tk.Label(root, text="Name:", font=("Arial", 14)).pack()
        self.name_entry = tk.Entry(root, font=("Arial", 14))
        self.name_entry.pack(pady=5)

        tk.Label(root, text="Roll No:", font=("Arial", 14)).pack()
        self.roll_entry = tk.Entry(root, font=("Arial", 14))
        self.roll_entry.pack(pady=5)

        self.start_btn = tk.Button(root, text="Start Quiz", font=("Arial", 16), command=self.start_quiz)
        self.start_btn.pack(pady=20)

    def disable_event(self):
        messagebox.showwarning("Not Allowed", "You cannot close the quiz until submission!")

    def start_quiz(self):
        self.name = self.name_entry.get().strip()
        self.roll = self.roll_entry.get().strip()

        if not self.name or not self.roll:
            messagebox.showerror("Error", "Please enter Name and Roll No")
            return

        # Clear screen
        for widget in self.root.winfo_children():
            widget.destroy()

        self.q_no = 0
        self.score = 0
        self.answers = {}
        self.show_question()

    def show_question(self):
        if self.q_no < len(quiz_data):
            q = quiz_data[self.q_no]

            tk.Label(self.root, text=f"Q{self.q_no+1}: {q['question']}", font=("Arial", 18), wraplength=800).pack(pady=20)

            self.var = tk.StringVar()
            for opt in q["options"]:
                tk.Radiobutton(self.root, text=opt, variable=self.var, value=opt, font=("Arial", 14)).pack(anchor="w")

            tk.Button(self.root, text="Next", font=("Arial", 14), command=self.next_question).pack(pady=20)

        else:
            self.submit_quiz()

    def next_question(self):
        chosen = self.var.get()
        if chosen:
            if chosen == quiz_data[self.q_no]["answer"]:
                self.score += 1
            self.answers[f"Q{self.q_no+1}"] = chosen

            for widget in self.root.winfo_children():
                widget.destroy()
            self.q_no += 1
            self.show_question()
        else:
            messagebox.showwarning("Warning", "Please select an answer!")

    def submit_quiz(self):
        total = len(quiz_data)
        result_text = f"{self.name} ({self.roll})\nYour Score: {self.score}/{total}"

        # Save to Excel
        data = {"Name": [self.name], "Roll No": [self.roll], "Score": [f"{self.score}/{total}"]}
        df = pd.DataFrame(data)

        if os.path.exists(file_name):
            old_df = pd.read_excel(file_name)
            df = pd.concat([old_df, df], ignore_index=True)

        df.to_excel(file_name, index=False)

        for widget in self.root.winfo_children():
            widget.destroy()

        tk.Label(self.root, text="Quiz Submitted Successfully!", font=("Arial", 20), fg="green").pack(pady=20)
        tk.Label(self.root, text=result_text, font=("Arial", 16)).pack(pady=20)
        tk.Button(self.root, text="Exit", font=("Arial", 14), command=self.root.destroy).pack(pady=20)

if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()
