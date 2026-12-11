import tkinter as tk
from tkinter import ttk

class ListeningPicker:
    def __init__(self, root):
        self.root = root
        root.title("Active Listening Response Picker")
        root.geometry("900x650")
        root.minsize(760, 560)
        self.items = [
            ("I have been preparing for the science fair for weeks, but my experiment still isn't working. I'm worried I won't be ready.",
             "It sounds like you've put a lot of effort into the science fair, and you're feeling worried because the experiment isn't working yet.",
             ["You should choose an easier experiment.", "Science fairs are usually very competitive.", "It sounds like you've put a lot of effort into the science fair, and you're feeling worried because the experiment isn't working yet."],
             "The best response reflects both the speaker's effort and their worry without immediately giving advice."),
            ("I was excited about joining the football team, but I didn't get selected. I feel disappointed because I practised every day.",
             "You were looking forward to joining the team, and not being selected feels disappointing after all that practice.",
             ["You can try another sport instead.", "You were looking forward to joining the team, and not being selected feels disappointing after all that practice.", "The coach probably had better players."],
             "This response summarizes the speaker's hope, the result and the emotion they shared."),
            ("My family is moving next month. I know the new place will be nice, but I will miss my friends and my old school.",
             "You see some positives about moving, but you are also sad about leaving familiar friends and school.",
             ["Moving is always a great opportunity.", "You see some positives about moving, but you are also sad about leaving familiar friends and school.", "You will make new friends, so don't worry."],
             "The response acknowledges both sides of the speaker's message rather than dismissing the sadness.")
        ]
        self.index = 0
        self.build()
        self.load()

    def build(self):
        f = ttk.Frame(self.root, padding=18); f.pack(fill="both", expand=True)
        ttk.Label(f, text="Active Listening Response Picker", font=("Segoe UI", 19, "bold")).pack(anchor="w")
        ttk.Label(f, text="Choose the response that best summarizes what the speaker said and how they feel.").pack(anchor="w", pady=(4, 12))
        self.progress = ttk.Label(f, text=""); self.progress.pack(anchor="e")
        ttk.Label(f, text="SPEAKER'S MESSAGE", font=("Segoe UI", 10, "bold")).pack(anchor="w")
        self.message = tk.Label(f, text="", bg="#eaf1f8", fg="#183b5b", font=("Segoe UI", 13), wraplength=820, justify="left", padx=16, pady=20, relief="groove")
        self.message.pack(fill="x", pady=8)
        ttk.Label(f, text="Choose the most attentive response:").pack(anchor="w", pady=(12, 5))
        self.options = ttk.Frame(f); self.options.pack(fill="x")
        ttk.Label(f, text="EXPLANATION", font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(16, 4))
        self.explanation = tk.Label(f, text="The explanation will appear after you choose a response.", bg="#f5f1e9", fg="#4c4032", font=("Segoe UI", 12), wraplength=820, justify="left", padx=14, pady=18, relief="groove")
        self.explanation.pack(fill="x")
        row = ttk.Frame(f); row.pack(fill="x", pady=12)
        ttk.Button(row, text="Next Message", command=self.next).pack(side="right")
        self.feedback = ttk.Label(f, text="Listen for the main idea and the speaker's feelings.", wraplength=820)
        self.feedback.pack(anchor="w")

    def load(self):
        message, correct, choices, explanation = self.items[self.index]
        self.correct = correct
        self.message.config(text=message)
        self.progress.config(text=f"Message {self.index + 1} of {len(self.items)}")
        for w in self.options.winfo_children(): w.destroy()
        for choice in choices:
            ttk.Button(self.options, text=choice, command=lambda c=choice: self.choose(c)).pack(fill="x", pady=4)
        self.explanation.config(text="Choose a response to reveal why it is effective.")
        self.feedback.config(text="A good listener reflects the speaker's meaning and emotion.")

    def choose(self, choice):
        _, correct, _, explanation = self.items[self.index]
        if choice == correct:
            self.feedback.config(text="Correct! This response shows understanding.")
            self.explanation.config(text=explanation)
        else:
            self.feedback.config(text="That response does not fully summarize the speaker. Try to include the main idea and feeling.")
            self.explanation.config(text="Listening tip: avoid jumping straight to advice or making assumptions. First reflect what the speaker communicated.")

    def next(self):
        self.index = (self.index + 1) % len(self.items)
        self.load()

if __name__ == "__main__":
    root = tk.Tk()
    ListeningPicker(root)
    root.mainloop()
