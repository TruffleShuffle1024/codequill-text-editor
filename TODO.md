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

## Phase 3: File Operations

- [x] **Implement New file functionality**
  - [x] Create new_file() method
  - [x] Clear text widget content with .delete()
  - [x] Reset current file path variable to None
  - [x] Update window title to show "Untitled"
  - [x] Test creating new file clears everything

- [x] **Implement Open file functionality**
  - [x] Create open_file() method
  - [x] Use filedialog.askopenfilename() to get file path
  - [x] Open and read file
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
  - [x] Add try-except block for error handling
  - [x] Test saving existing files

- [x] **Implement Save As functionality**
- [x] Create save_as_file() method
- [x] Use filedialog.asksaveasfilename() to get save path
- [x] Add default extension (.txt)
- [x] Get all text content from widget
- [x] Write content to selected file path
- [x] Store new file path in variable
- [x] Update window title with new file name
- [x] Add try-except block for error handling
- [x] Test saving with different names