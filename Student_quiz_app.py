import tkinter as tk
from tkinter import messagebox
import pandas as pd
import os

# File to store results
file_name = "quiz_results.xlsx"

# Quiz Questions
quiz_data = [
    {"question": "What is the capital of India?", "options": ["Delhi", "Mumbai", "Kolkata", "Chennai"], "answer": "Delhi"},
    {"question": "Which language is used for web apps?", "options": ["Python", "JavaScript", "C++", "All of these"], "answer": "All of these"},
    {"question": "What is 2 + 2 * 2?", "options": ["6", "8", "4", "2"], "answer": "6"},
    {"question": "Who is known as the Father of Computers?", "options": ["Charles Babbage", "Alan Turing", "Newton", "Edison"], "answer": "Charles Babbage"},
]

class QuizApp:
    def update_timer(self):
         mins, secs = divmod(self.time_left, 60)
         time_format = f"{mins:02d}:{secs:02d}"
         self.timer_label.config(text=f"Time Remaining: {time_format}")
    def submit_quiz(self):
         # existing code to save results...
         messagebox.showinfo("Quiz Submitted", f"Your score: {self.score}/{len(self.questions)}")
         self.root.destroy()  # closes the window after submission
         if self.time_left > 0:
            self.time_left -= 1
            self.root.after(1000, self.update_timer)  # call again after 1 second
         else:
            # Auto submit when time ends
            messagebox.showinfo("Time Up!", "Your time is over. Quiz will be submitted automatically.")
            self.submit_quiz()

    def __init__(self, root):
        self.root = root
        self.root.title("Student Quiz App")
        self.root.geometry("900x600")
        self.root.config(bg="#f0f4f7")
        self.root.protocol("WM_DELETE_WINDOW", self.disable_event)  # Prevent closing

        # Intro screen
        self.build_intro_screen()

    def disable_event(self):
        messagebox.showwarning("Not Allowed", "You cannot close the quiz until submission!")

    def build_intro_screen(self):
        tk.Label(self.root, text="Welcome to Department Quiz", font=("Arial", 22, "bold"), bg="#f0f4f7").pack(pady=20)
        self.time_left = 300   # exam duration in seconds (e.g. 300 = 5 minutes)
        self.timer_label = tk.Label(self.root, text="", font=("Arial", 14), fg="red")
        self.timer_label.pack(pady=5)
        self.update_timer()
        form_frame = tk.Frame(self.root, bg="white", bd=2, relief="ridge", padx=20, pady=20)
        form_frame.pack(pady=30)

        tk.Label(form_frame, text="Name:", font=("Arial", 14), bg="white").grid(row=0, column=0, sticky="w", pady=5)
        self.name_entry = tk.Entry(form_frame, font=("Arial", 14), width=30)
        self.name_entry.grid(row=0, column=1, pady=5)

        tk.Label(form_frame, text="Roll No:", font=("Arial", 14), bg="white").grid(row=1, column=0, sticky="w", pady=5)
        self.roll_entry = tk.Entry(form_frame, font=("Arial", 14), width=30)
        self.roll_entry.grid(row=1, column=1, pady=5)

        self.start_btn = tk.Button(self.root, text="Start Quiz", font=("Arial", 16, "bold"), bg="#4CAF50", fg="white", width=15, command=self.start_quiz)
        self.start_btn.pack(pady=20)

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
        for widget in self.root.winfo_children():
            widget.destroy()

        if self.q_no < len(quiz_data):
            q = quiz_data[self.q_no]

            # Progress Label
            tk.Label(self.root, text=f"Question {self.q_no+1} of {len(quiz_data)}", font=("Arial", 14), bg="#f0f4f7").pack(pady=10)

            # Question Card
            card = tk.Frame(self.root, bg="white", bd=2, relief="groove", padx=20, pady=20)
            card.pack(pady=20, fill="both", expand=True)

            tk.Label(card, text=q["question"], font=("Arial", 18, "bold"), wraplength=800, bg="white").pack(pady=20)

            self.var = tk.StringVar(value=-1)
            for opt in q["options"]:
                tk.Radiobutton(card, text=opt, variable=self.var, value=opt, font=("Arial", 14), bg="white").pack(anchor="w", pady=5)

            # Navigation Buttons
            tk.Button(self.root, text="Next", font=("Arial", 14, "bold"), bg="#2196F3", fg="white", width=12, command=self.next_question).pack(pady=20)

        else:
            self.submit_quiz()

    def next_question(self):
        chosen = self.var.get()
        if chosen:
            if chosen == quiz_data[self.q_no]["answer"]:
                self.score += 1
            self.answers[f"Q{self.q_no+1}"] = chosen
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

        tk.Label(self.root, text="✅ Quiz Submitted Successfully!", font=("Arial", 22, "bold"), fg="green", bg="#f0f4f7").pack(pady=20)
        tk.Label(self.root, text=result_text, font=("Arial", 16), bg="#f0f4f7").pack(pady=20)
        tk.Button(self.root, text="Exit", font=("Arial", 14, "bold"), bg="red", fg="white", width=12, command=self.root.destroy).pack(pady=20)

if __name__ == "__main__":
    root = tk.Tk()
    root.attributes("-fullscreen", True)   # Makes window fullscreen
    root.attributes("-topmost", True)      # Keeps window on top of other apps
    app = QuizApp(root)
    root.mainloop()
