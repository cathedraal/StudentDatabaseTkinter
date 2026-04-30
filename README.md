# Student Database Tkinter
An interface for the student database I made as a result of learning Python libraries back in August 2024.

It's a desktop-based CRUD application designed to manage student records, grades, and academic performance. Built with Python using the Tkinter library for the graphical interface and a file-based system for data storage. Built using Tkinter and os libraries.

# Key Features
Student Profiles: Create and store detailed records for students including names and unique IDs.

Grade Management: Dynamic grading system where you can add or remove scores for any subject.

Database Persistence: All data is saved to and loaded from a .txt file, ensuring records are kept between sessions.

Information Retrieval: Search and view comprehensive reports for individual students.

Full CRUD Functionality:

Create: Add new students to the system.

Read: View student details and academic summaries.

Update: Modify grades and student info.

Delete: Remove specific grades or entire student profiles from the database.

# Technical Stack
Language: Python 3.12

GUI Framework: Tkinter

Storage: File I/O (Plain Text Database)

Paradigm: Object-Oriented Programming (OOP)

# Architectural Highlights
This project allowed me to practice several core software development concepts:

Object-Oriented Programming: I used Classes to model Student objects, encapsulating their data (grades, names) and behaviors.

File Handling: Implemented logic to parse and write structured data to text files, handling data serialization manually.

UI/UX Logic: Designed a functional interface with Tkinter, managing windows, input fields.

# How to Use
Ensure you have Python installed.

Bash
python main.py
Use the interface to add a student, then click on their profile to manage grades.
