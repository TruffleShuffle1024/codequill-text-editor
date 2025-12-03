# Text Editor TODO List

## Phase 1: Basic Setup ✅ COMPLETE

- [x] **Set up the basic window**
  - [x] Create TextEditor class inheriting from tk.Tk
  - [x] Set window title to "CodeQuill"
  - [x] Set initial size to 800x600
  - [x] Make window resizable
  - [x] Test that window appears correctly

- [x] **Add text widget with scrollbars**
  - [x] Create ScrolledText widget (includes scrollbar!)
  - [x] Use .pack() to fill window (fill=tk.BOTH, expand=True)
  - [x] Test scrolling works with long text

## Phase 2: Menu System ✅ COMPLETE

- [x] **Create menu bar structure**
  - [x] Create main Menu widget
  - [x] Add File menu cascade
  - [x] Add Edit menu cascade
  - [x] Attach menu to window with .config(menu=...)
  - [x] Test menus appear and drop down

- [x] **Build File menu items**
  - [x] Add "New" command
  - [x] Add "Open" command
  - [x] Add "Save" command
  - [x] Add "Save As" command
  - [x] Add separator line
  - [x] Add "Exit" command
  - [x] Test all menu items are clickable

- [x] **Build Edit menu items**
  - [x] Add "Cut" command
  - [x] Add "Copy" command
  - [x] Add "Paste" command
  - [x] Add separator line
  - [x] Add "Undo" command
  - [x] Add "Redo" command
  - [x] Test all menu items are clickable

## Phase 3: File Operations ✅ COMPLETE

- [x] **Implement New file functionality**
  - [x] Create new_file() method
  - [x] Clear text widget content with .delete()
  - [x] Reset current file path variable to None
  - [x] Update window title to show "Untitled"
  - [x] Test creating new file clears everything

- [x] **Implement Open file functionality**
  - [x] Create open_file() method
  - [x] Import filedialog from tkinter
  - [x] Use filedialog.askopenfilename() to get file path
  - [x] Open and read file with proper encoding (UTF-8)
  - [x] Clear text widget and insert file content
  - [x] Store current file path in variable
  - [x] Update window title to show file name
  - [x] Add try-except block for error handling
  - [x] Test opening different text files

- [x] **Implement Save file functionality**
  - [x] Create save_file() method
  - [x] Check if file path already exists
  - [x] If exists, write content to existing file
  - [x] If not exists, call save_as_file() instead
  - [x] Get all text content from widget
  - [x] Write to file with UTF-8 encoding
  - [x] Add try-except block for error handling
  - [x] Test saving existing files

- [x] **Implement Save As functionality**
  - [x] Create save_as_file() method
  - [x] Import filedialog from tkinter
  - [x] Use filedialog.asksaveasfilename() to get save path
  - [x] Add default extension (.txt)
  - [x] Get all text content from widget
  - [x] Write content to selected file path
  - [x] Store new file path in variable
  - [x] Update window title with new file name
  - [x] Add try-except block for error handling
  - [x] Test saving with different names

- [x] **Implement Exit functionality**
  - [x] Use self.quit() in File menu
  - [x] Test that application closes properly

## Phase 4: Edit Operations ✅ COMPLETE

- [x] **Enable undo/redo in text widget**
  - [x] Add undo=True parameter when creating Text widget
  - [x] Set maxundo parameter (e.g., maxundo=20)
  - [x] Test undo/redo works by typing and undoing

- [x] **Implement Cut functionality**
  - [x] Create cut command in Edit menu
  - [x] Use text_widget.event_generate("<<Cut>>")
  - [x] Test cutting selected text

- [x] **Implement Copy functionality**
  - [x] Create copy command in Edit menu
  - [x] Use text_widget.event_generate("<<Copy>>")
  - [x] Test copying selected text

- [x] **Implement Paste functionality**
  - [x] Create paste command in Edit menu
  - [x] Use text_widget.event_generate("<<Paste>>")
  - [x] Test pasting text from clipboard

- [x] **Implement Undo functionality**
  - [x] Create undo command in Edit menu
  - [x] Call text_widget.edit_undo()
  - [x] Test undoing multiple actions

- [x] **Implement Redo functionality**
  - [x] Create redo command in Edit menu
  - [x] Call text_widget.edit_redo()
  - [x] Test redoing multiple actions

## Phase 5: Keyboard Shortcuts ✅ COMPLETE

- [x] **Create bind_shortcuts method**
  - [x] Call bind_shortcuts() in __init__
  - [x] Test method is being called

- [x] **Add File operation shortcuts**
  - [x] Bind Ctrl+N to new_file: `<Control-n>`
  - [x] Bind Ctrl+O to open_file: `<Control-o>`
  - [x] Bind Ctrl+S to save_file: `<Control-s>`
  - [x] Bind Ctrl+Shift+S to save_as_file: `<Control-Shift-s>`
  - [x] Test all file shortcuts work

- [x] **Add Edit operation shortcuts**
  - [x] Bind Ctrl+X to cut: `<Control-x>`
  - [x] Bind Ctrl+C to copy: `<Control-c>`
  - [x] Bind Ctrl+V to paste: `<Control-v>`
  - [x] Bind Ctrl+Z to undo: `<Control-z>`
  - [x] Bind Ctrl+Y to redo: `<Control-y>`
  - [x] Test all edit shortcuts work

## Phase 6: Track Changes ✅ COMPLETE

- [x] **Implement unsaved changes tracking**
  - [x] Create boolean variable to track if modified (e.g., self.is_modified = False)
  - [x] Bind to <<Modified>> event on text widget
  - [x] Create method to handle modification events
  - [x] Set modified flag to True when text changes
  - [x] Reset modified flag to False after saving
  - [x] Update window title to show asterisk (*) when modified
  - [x] Test that asterisk appears when typing

- [x] **Add save prompt before closing**
  - [x] Override window close event with protocol("WM_DELETE_WINDOW", ...)
  - [x] Create exit_app() method (different from quit)
  - [x] Check if document has unsaved changes
  - [x] Use messagebox.askyesnocancel() to prompt user
  - [x] Save if user clicks Yes
  - [x] Close without saving if user clicks No
  - [x] Cancel close if user clicks Cancel
  - [x] Test prompt appears only when there are changes

- [x] **Add save prompt before opening new file**
  - [x] Check for unsaved changes at start of new_file() method
  - [x] Prompt user to save before clearing
  - [x] Handle user response (Yes/No/Cancel)
  - [x] Test prompt works correctly

- [x] **Add save prompt before opening existing file**
  - [x] Check for unsaved changes at start of open_file() method
  - [x] Prompt user to save before opening
  - [x] Handle user response (Yes/No/Cancel)
  - [x] Test prompt works correctly

## Phase 7: Status Bar (Optional)

- [ ] **Create status bar**
  - [ ] Create tk.Label at bottom of window
  - [ ] Use .pack(side=tk.BOTTOM, fill=tk.X, anchor=tk.W)
  - [ ] Set relief=tk.SUNKEN and border for visual separation
  - [ ] Test status bar appears at bottom

- [ ] **Show line and column numbers**
  - [ ] Create method to get cursor position
  - [ ] Use text_widget.index(tk.INSERT)
  - [ ] Parse line and column from index (format: "line.column")
  - [ ] Update status bar label text with "Line: X | Column: Y"
  - [ ] Bind to <<KeyRelease>> and <<ButtonRelease>> events
  - [ ] Test line/column updates when typing and clicking

- [ ] **Display current file path**
  - [ ] Show file path or "Untitled" in status bar
  - [ ] Update when opening or saving files
  - [ ] Consider truncating long paths for display
  - [ ] Test file path displays correctly

## Phase 8: Polish & Testing

- [ ] **Add application icon (optional)**
  - [ ] Create or find .ico file (Windows) or .png (Mac/Linux)
  - [ ] Use .iconbitmap() or .iconphoto() to set window icon
  - [ ] Test icon appears in taskbar and title bar

- [ ] **Test all features together**
  - [ ] Create new file and type text
  - [ ] Save file
  - [ ] Close and reopen application
  - [ ] Open saved file
  - [ ] Make changes and save
  - [ ] Test all keyboard shortcuts
  - [ ] Test all menu items
  - [ ] Test unsaved changes prompts
  - [ ] Test with large files (1000+ lines)
  - [ ] Test with different file types (.txt, .py, .md)

- [ ] **Error handling review**
  - [ ] Test opening non-existent file
  - [ ] Test opening binary file (image, exe, etc.)
  - [ ] Test saving to protected directory (no permissions)
  - [ ] Test with no file selected in dialogs (click Cancel)
  - [ ] Verify all errors show user-friendly messages

- [ ] **Code cleanup**
  - [ ] Add docstrings to all methods
  - [ ] Add comments for complex sections
  - [ ] Remove any debug print statements
  - [ ] Remove test text generation code
  - [ ] Check consistent indentation (4 spaces)
  - [ ] Organize imports at top alphabetically
  - [ ] Remove unused imports

- [ ] **Final Git commit**
  - [ ] Commit final version with all phases complete
  - [ ] Push to GitHub
  - [ ] Add README.md with project description and features
  - [ ] Add screenshots (optional)

## Future Enhancements (Ideas for Later)

- [ ] **Find and Replace**
  - [ ] Add Find dialog with search box
  - [ ] Add Replace dialog
  - [ ] Implement search functionality with highlighting
  - [ ] Add "Find Next" and "Find Previous" buttons
  - [ ] Add "Replace All" functionality

- [ ] **Font customization**
  - [ ] Add Format or View menu
  - [ ] Allow font family selection (Arial, Courier, etc.)
  - [ ] Allow font size adjustment (10pt, 12pt, 14pt, etc.)
  - [ ] Add bold/italic toggle options
  - [ ] Save font preferences

- [ ] **Theme/Dark mode**
  - [ ] Create color scheme variables
  - [ ] Add View menu with "Dark Mode" toggle
  - [ ] Implement dark mode colors (dark bg, light text)
  - [ ] Implement light mode colors
  - [ ] Save theme preference between sessions

- [ ] **Line numbers**
  - [ ] Add separate Text widget for line numbers
  - [ ] Position line numbers on the left side
  - [ ] Synchronize scrolling with main text
  - [ ] Update line numbers dynamically as text changes
  - [ ] Add toggle to show/hide line numbers

- [ ] **Syntax highlighting**
  - [ ] Research Pygments library for syntax coloring
  - [ ] Add file type detection based on extension
  - [ ] Implement basic syntax coloring for Python
  - [ ] Add support for multiple languages (HTML, CSS, JS)
  - [ ] Make highlighting optional via View menu

- [ ] **Recent files list**
  - [ ] Store recent file paths in a config file or list
  - [ ] Add "Recent Files" submenu in File menu
  - [ ] Limit to last 5-10 files
  - [ ] Implement quick open from recent files
  - [ ] Clear recent files option

- [ ] **Word wrap toggle**
  - [ ] Add option to toggle word wrap on/off
  - [ ] Add to View menu
  - [ ] Remember preference between sessions

- [ ] **Print functionality**
  - [ ] Add Print option to File menu
  - [ ] Implement print dialog
  - [ ] Add print preview

- [ ] **Auto-save**
  - [ ] Add auto-save feature every N minutes
  - [ ] Save to temporary file
  - [ ] Recover from auto-save on crash

## Bugs & Issues

- [ ] (Add any bugs you discover here)

---