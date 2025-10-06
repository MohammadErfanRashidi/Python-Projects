import tkinter as tk
from tkinter import messagebox

class QuizGame:
    def __init__(self, master):
        self.master = master
        self.master.title("Quiz Game")
        
        self.questions = [
            {"question": "What is the capital of France?", "options": ["Paris", "London", "Berlin", "Madrid"], "answer": "Paris"},
            {"question": "What is 2 + 2?", "options": ["3", "4", "5", "6"], "answer": "4"},
            {"question": "What is the largest planet in our solar system?", "options": ["Earth", "Mars", "Jupiter", "Saturn"], "answer": "Jupiter"},
            {"question": "What is the chemical symbol for water?", "options": ["O2", "H2O", "CO2", "H2"], "answer": "H2O"},
            {"question": "Who wrote 'Romeo and Juliet'?", "options": ["Mark Twain", "Charles Dickens", "Shakespeare", "Hemingway"], "answer": "Shakespeare"}
        ]
        self.current_question = 0
        self.score = 0
        self.user_answers = []

        self.create_widgets()

    def create_widgets(self):
        self.question_label = tk.Label(self.master, text="", font=("Arial", 16))
        self.question_label.pack(pady=20)

        self.var = tk.StringVar()
        self.options_frame = tk.Frame(self.master)
        self.options_frame.pack(pady=10)

        self.option_buttons = []
        for i in range(4):
            btn = tk.Radiobutton(self.options_frame, text="", variable=self.var, value="", font=("Arial", 14))
            btn.pack(anchor='w')
            self.option_buttons.append(btn)

        self.submit_button = tk.Button(self.master, text="Submit Answer", command=self.check_answer)
        self.submit_button.pack(pady=10)

        self.result_label = tk.Label(self.master, text="", font=("Arial", 14))
        self.result_label.pack(pady=20)

        self.display_question()

    def display_question(self):
        if self.current_question < len(self.questions):
            question_data = self.questions[self.current_question]
            self.question_label.config(text=question_data["question"])
            self.var.set(None)
            for i, option in enumerate(question_data["options"]):
                self.option_buttons[i].config(text=option, value=option)
            self.result_label.config(text="")
        else:
            self.end_game()

    def check_answer(self):
        user_answer = self.var.get()
        self.user_answers.append(user_answer)
        correct_answer = self.questions[self.current_question]["answer"]
        if user_answer == correct_answer:
            self.score += 1
        self.current_question += 1
        self.display_question()

    def end_game(self):
        result_message = f"Your score: {self.score}/{len(self.questions)}\n\n"
        result_message += "Answers:\n"
        for i, question in enumerate(self.questions):
            result_message += f"Q: {question['question']}\n"
            result_message += f"Your Answer: {self.user_answers[i]}\n"
            result_message += f"Correct Answer: {question['answer']}\n\n"
        
        messagebox.showinfo("Quiz Finished", result_message)
        self.master.quit()

if __name__ == "__main__":
    root = tk.Tk()
    app = QuizGame(root)
    root.mainloop()
