import tkinter as tk
from tkinter import filedialog, messagebox
import tkinter.scrolledtext as tkst

class TextEditor(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("CodeQuill")
        self.geometry("800x600")
        self.file_path = None
        self.is_modified = False

        self.create_widgets()
        self.create_menu()
        self.bind_shortcuts()
        self.protocol("WM_DELETE_WINDOW", self.exit_app)

    def exit_app(self):
        if self.confirm_unsaved_changes():
            self.destroy()

    def confirm_unsaved_changes(self):
        if not self.is_modified:
            return True
        response = messagebox.askyesnocancel("Unsaved Changes", "Save changes before continuing?")
        if response is None:    # Cancel
            return False
        elif response:          # Yes
            self.save_file()
            return True
        else:                   # No
            return True

    def create_widgets(self):
        self.text_area = tkst.ScrolledText(self, wrap=tk.WORD, undo=True, maxundo=20)
        self.text_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        self.text_area.bind("<<Modified>>", self.on_text_modified)

        # TEMPORARY: Add test text
        #test_text = "\n".join([f"Line {i + 1}: This is a test line to check scrolling." for i in range(100)])
        #self.text_area.insert("1.0", test_text)

    def update_title(self):
        filename = self.file_path if self.file_path else "Untitled"
        if self.is_modified:
            self.title(f"* {filename} - CodeQuill")
        else:
            self.title(f"{filename} - CodeQuill")

    def on_text_modified(self, event=None):
        if self.text_area.edit_modified(): # Only trigger when it actually changed
            self.is_modified = True
            self.update_title()
            # Reset the modified flag so the event can fire again
            self.text_area.edit_modified(False)

    def create_menu(self):
        menubar = tk.Menu(self)
        self.config(menu=menubar) # Attach the menubar to the root window

        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)  # tearoff=0 prevents a detachable menu
        menubar.add_cascade(label="File", menu=file_menu)  # Add "File" to the menubar
        file_menu.add_command(label="New", command=self.new_file)
        file_menu.add_command(label="Open", command=self.open_file)
        file_menu.add_command(label="Save", command=self.save_file)
        file_menu.add_command(label="Save As", command=self.save_as_file)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.exit_app)

        # Edit menu
        edit_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Edit", menu=edit_menu)
        edit_menu.add_command(label="Undo", command=self.text_area.edit_undo)
        edit_menu.add_command(label="Redo", command=self.text_area.edit_redo)
        edit_menu.add_separator()
        edit_menu.add_command(label="Cut", command=lambda: self.text_area.event_generate("<<Cut>>"))
        edit_menu.add_command(label="Copy", command=lambda: self.text_area.event_generate("<<Copy>>"))
        edit_menu.add_command(label="Paste", command=lambda: self.text_area.event_generate("<<Paste>>"))

    def bind_shortcuts(self):
        self.bind("<Control-n>", lambda event: self.new_file())
        self.bind("<Control-o>", lambda event: self.open_file())
        self.bind("<Control-s>", lambda event: self.save_file())
        self.bind("<Control-Shift-s>", lambda event: self.save_as_file())
        self.bind("<Control-z>", lambda event: self.text_area.edit_undo())
        self.bind("<Control-y>", lambda event: self.text_area.edit_redo())
        self.bind("<Control-x>", lambda event: self.text_area.event_generate("<<Cut>>"))
        self.bind("<Control-c>", lambda event: self.text_area.event_generate("<<Copy>>"))
        self.bind("<Control-v>", lambda event: self.text_area.event_generate("<<Paste>>"))

    def new_file(self):
        if not self.confirm_unsaved_changes():
            return

        self.text_area.delete("1.0", tk.END)
        self.file_path = None
        self.is_modified = False
        self.update_title()

    def open_file(self):
        if not self.confirm_unsaved_changes():
            return

        path = filedialog.askopenfilename(
            filetypes=[("Text Files", "*.txt"), ("Python Files", "*.py"), ("All Files", "*.*")]
        )
        if path:
            try:
                with open(path, "r", encoding="utf-8") as file:
                    self.text_area.delete("1.0", tk.END)
                    self.text_area.insert(tk.END, file.read())

                self.file_path = path
                self.is_modified = False  # Reset modified flag after opening
                self.update_title()  # Update window title
            except Exception as e:
                messagebox.showerror("Error", f"Could not open file:\n{e}")

    def save_file(self):
        if self.file_path:
            try:
                with open(self.file_path, "w", encoding="utf-8") as file:
                    file.write(self.text_area.get("1.0", tk.END))
                    self.is_modified = False
                    self.update_title()
            except Exception as e:
                messagebox.showerror("Error", f"Could not save file:\n{e}")
        else:
            self.save_as_file()

    def save_as_file(self):
        path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("Python Files", "*.py"), ("All Files", "*.*")]
        )
        if path:
            try:
                with open(path, "w", encoding="utf-8") as file:  #
                    file.write(self.text_area.get("1.0", tk.END))
                self.file_path = path
                self.is_modified = False
                self.update_title()
            except Exception as e:
                messagebox.showerror("Error", f"Could not save file:\n{e}")