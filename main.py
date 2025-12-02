import tkinter as tk
from tkinter import filedialog, messagebox
import tkinter.scrolledtext as tkst


class TextEditor(tk.Tk):
    def __init__(self):
        super().__init__()
        # TODO 1: Set up window properties
        self.title("CodeQuill")
        self.geometry("800x600")

        # TODO 2: Create text widget
        self.create_widgets()

    def create_widgets(self):
        self.text_area = tkst.ScrolledText(self, wrap=tk.WORD)
        self.text_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

        # TEMPORARY: Add test text
        test_text = "\n".join([f"Line {i + 1}: This is a test line to check scrolling." for i in range(100)])
        self.text_area.insert("1.0", test_text)

    # TODO 3: Create menu bar
    def create_menu(self):
        # TODO 3: Menu creation logic
        pass

    def new_file(self):
        # TODO 4: Implement new file
        pass

    def open_file(self):
        # TODO 4: Implement open file
        pass

    # ... more methods for each functionality


if __name__ == "__main__":
    app = TextEditor()
    app.mainloop()