import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd

file_name = "quiz_results.xlsx"

class ResultAnalysisApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quiz Result Analysis")
        self.root.geometry("700x500")

        # Load Data
        try:
            self.df = pd.read_excel(file_name)
        except FileNotFoundError:
            messagebox.showerror("Error", f"{file_name} not found!")
            self.root.destroy()
            return

        # Convert scores
        self.df["Marks"] = self.df["Score"].apply(lambda x: int(str(x).split("/")[0]))
        self.df["Total"] = self.df["Score"].apply(lambda x: int(str(x).split("/")[1]))

        # Sort by marks
        self.df_sorted = self.df.sort_values(by="Marks", ascending=False)

        # Summary
        highest_score = self.df_sorted.iloc[0]["Marks"]
        topper = self.df_sorted.iloc[0]["Name"]
        average_score = self.df["Marks"].mean()
        total_students = len(self.df)

        summary_text = (
            f"Total Students: {total_students}\n"
            f"Highest Score: {highest_score} ({topper})\n"
            f"Average Score: {average_score:.2f}/{self.df['Total'].iloc[0]}"
        )

        tk.Label(root, text="📊 Quiz Result Analysis", font=("Arial", 18, "bold")).pack(pady=10)
        tk.Label(root, text=summary_text, font=("Arial", 14), justify="left").pack(pady=10)

        # Table (Treeview)
        columns = ("Roll No", "Name", "Marks", "Score")
        self.tree = ttk.Treeview(root, columns=columns, show="headings", height=15)
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor="center", width=150)

        # Insert Data
        for _, row in self.df_sorted.iterrows():
            self.tree.insert("", "end", values=(row["Roll No"], row["Name"], row["Marks"], row["Score"]))

        self.tree.pack(pady=10, fill="both", expand=True)

        # Export Button
        tk.Button(root, text="Export Ranking to Excel", font=("Arial", 12), command=self.export_results).pack(pady=10)

    def export_results(self):
        self.df_sorted.to_excel("quiz_ranking.xlsx", index=False)
        messagebox.showinfo("Exported", "Ranking saved as quiz_ranking.xlsx")

# Run GUI
if __name__ == "__main__":
    root = tk.Tk()
    app = ResultAnalysisApp(root)
    root.mainloop()
