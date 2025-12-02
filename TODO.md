# Text Editor TODO List

## Phase 1: Basic Setup

- [x] **Set up the basic window**
  - [x] Create TextEditor class inheriting from tk.Tk
  - [x] Set window title to "Text Editor"
  - [x] Set initial size to 800x600
  - [x] Make window resizable
  - [x] Test that window appears correctly

- [x] **Add text widget with scrollbars**
  - [x] Create ScrolledText widget (includes scrollbar!)
  - [x] Use .pack() to fill window (fill=tk.BOTH, expand=True)
  - [x] Test scrolling works with long text

## Phase 2: Menu System

- [ ] **Create menu bar structure**
  - [ ] Create main Menu widget
  - [ ] Add File menu cascade
  - [ ] Add Edit menu cascade
  - [ ] Attach menu to window with .config(menu=...)
  - [ ] Test menus appear and drop down

- [ ] **Build File menu items**
  - [ ] Add "New" command
  - [ ] Add "Open" command
  - [ ] Add "Save" command
  - [ ] Add "Save As" command
  - [ ] Add separator line
  - [ ] Add "Exit" command
  - [ ] Test all menu items are clickable

- [ ] **Build Edit menu items**
  - [ ] Add "Cut" command
  - [ ] Add "Copy" command
  - [ ] Add "Paste" command
  - [ ] Add separator line
  - [ ] Add "Undo" command
  - [ ] Add "Redo" command
  - [ ] Test all menu items are clickable

## Phase 3: File Operations

- [ ] **Implement New file functionality**
  - [ ] Create new_file() method
  - [ ] Clear text widget content with .delete()
  - [ ] Reset current file path variable to None
  - [ ] Update window title to show "Untitled"
  - [ ] Test creating new file clears everything

- [ ] **Implement Open file functionality**
  - [ ] Create open_file() method
  - [ ] Import filedialog from tkinter
  - [ ] Use filedialog.askopenfilename() to get file path
  - [ ] Open and read