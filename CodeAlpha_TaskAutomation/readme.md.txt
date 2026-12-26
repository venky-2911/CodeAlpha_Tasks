# Task 3: Task Automation with Python Scripts

## CodeAlpha Python Programming Internship

### Project Overview
This project is the third task of my Python Programming Internship at **CodeAlpha**.

The objective of this task is to automate a repetitive file management operation using Python. This script automatically identifies and moves all `.jpg` image files from a Source folder to a Destination folder.

### Features
- Automatically identifies JPG image files.
- Moves images from one folder to another.
- Creates the Destination folder if it does not exist.
- Counts the total number of files moved.
- Displays the execution status and result.

### Technologies Used
- **Programming Language:** Python
- **Modules:**
  - `os` – File and directory operations.
  - `shutil` – Moving files between folders.

### Project Structure
```text
Task-3/
│
├── task3.py
│
├── Source/
│   ├── image1.jpg
│   ├── image2.jpg
│   └── image3.jpg
│
└── Destination/
```

### How to Run the Project

**Step 1:** Clone or download this repository.

**Step 2:** Open the project folder in VS Code.

**Step 3:** Place JPG images inside the `Source` folder.

**Step 4:** Open the terminal and execute:

```bash
python task3.py
```

**Step