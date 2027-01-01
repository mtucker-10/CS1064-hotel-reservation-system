# Python Hotel Reservation System

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Interface](https://img.shields.io/badge/Interface-Command%20Line-555555)
![Project](https://img.shields.io/badge/Project-Academic-861F41)

## Overview

A command-line hotel reservation system developed by Maxwell Tucker for CS 1064 at Virginia Tech (Spring 2026). The repository contains three progressive implementations that demonstrate the transition from basic reservation cost calculations to a file-backed reservation management application with full CRUD (Create, Read, Update, Delete) functionality.

Each project is a standalone Python program that builds upon the concepts introduced in the preceding project.

## Project progression

| Project | Description | Programming concepts |
| --- | --- | --- |
| [Project 1](Project_1/project1.py) | Basic reservation creation and cost calculation using a fixed nightly rate | Functions, conditionals, loops, user input, formatted output |
| [Project 2](Project_2/project2.py) | Multiple room types, reservation viewing, and saving/loading records | Lists, dictionaries, iteration, file I/O, exception handling |
| [Project 3](Project_3/project3.py) | Reservation management with unique IDs, editing, deletion, and persistent storage | Dictionary-based record management, CRUD operations, random ID generation, modular design |

## Features

| Feature | Project 1 | Project 2 | Project 3 |
| --- | :---: | :---: | :---: |
| Interactive command-line menu | Yes | Yes | Yes |
| Reservation creation | Yes | Yes | Yes |
| Age-based discounts and sales tax | Yes | Yes | Yes |
| Multiple room types | — | Yes | Yes |
| View stored reservations | — | Yes | Yes |
| Save and load reservations | — | Yes | Yes |
| Unique reservation IDs | — | — | Yes |
| Edit reservations | — | — | Yes |
| Delete reservations | — | — | Yes |

## Reservation pricing

Project 1 uses a fixed nightly rate of $120. Projects 2 and 3 support the following room categories:

| Room type | Standard nightly rate |
| --- | ---: |
| Single | $100.00 |
| Double | $125.00 |
| King | $150.00 |
| Suite | $200.00 |

All three projects apply the following age-based discounts:

- Under 22: 10% discount
- Ages 22–64: Standard rate
- Age 65 and older: 15% discount

A 6% sales tax is applied after calculating the discounted cost of the stay.

```text
Reservation total = nightly rate × (1 − discount) × nights × 1.06
```

For example, a 20-year-old guest booking a double room for three nights pays $357.75 after the discount and tax.

## Repository structure

```text
CS1064_Python_Hotel_Reservation_System_Projects_1-3/
├── README.md
├── Project_1/
│   ├── project1.py
│   └── project_1_instructions.docx
├── Project_2/
│   ├── project2.py
│   └── project_2_instructions.docx
└── Project_3/
    ├── project3.py
    └── project_3_instructions.docx
```

Each project directory includes its Python implementation and accompanying assignment instructions.

## Getting started

### Requirements

- Python 3
- A terminal or Python-compatible IDE
- Git (optional, for cloning the repository)

No third-party Python packages are required. Project 3 uses Python's built-in `random` module.

### Installation

```bash
git clone https://github.com/mtucker-10/CS1064_Python_Hotel_Reservation_System_Projects_1-3.git
cd CS1064_Python_Hotel_Reservation_System_Projects_1-3
```

### Running the projects

Run the desired command from the repository root:

**Project 1**
```bash
(cd Project_1 && python3 project1.py)
```

**Project 2**
```bash
(cd Project_2 && python3 project2.py)
```

**Project 3 (recommended for the most complete implementation)**
```bash
(cd Project_3 && python3 project3.py)
```

The commands above use subshells supported by macOS and Linux terminals. Alternatively, navigate into the relevant project directory and run its Python script directly.

## Project 3 — Reservation management

The final implementation provides the following interactive menu:

```text
Select an option from the following menu:
1. Create a reservation
2. View reservations
3. Edit reservation
4. Delete reservation
5. Save reservations
6. Load reservations
7. Exit the program
```

Reservations are stored in a dictionary keyed by randomly generated IDs in the format `PHS-734-XXX`. The program checks newly generated IDs against existing records to avoid collisions.

Each reservation contains the guest's first name, last name, room type, number of nights, and age. Editing a reservation updates its room type and duration and recalculates its total cost.

### Data persistence

Projects 2 and 3 use a local plain-text file named `reservations.txt`. The file is created or overwritten when the user selects the save option. Loading replaces the current in-memory reservation collection with the loaded records (or an empty collection if loading fails).

The two projects use different file formats: Project 2 stores reservation details without an ID, while Project 3 includes a reservation ID at the beginning of each record. Run each project from its own directory to keep these files separate. Reservations are not automatically saved when exiting.

## Technical skills demonstrated

- Python fundamentals and procedural programming
- Functional decomposition and reusable functions
- Conditional logic and menu-driven control flow
- Lists, nested lists, and dictionaries
- CRUD operations and unique record identifiers
- Local file reading and writing
- Basic input validation and exception handling
- Business logic and financial calculations
- Function documentation through docstrings

## Scope and potential enhancements

This application is an educational prototype rather than a production hotel booking platform. Potential enhancements include comprehensive numeric input validation, more robust record serialization, database-backed storage, room availability tracking, improved exception handling, and automated testing.

The current text-file storage is not encrypted. Use fictional guest data when demonstrating the application.

## Academic context

- **Author:** Maxwell Tucker
- **Institution:** Virginia Tech
- **Course:** CS 1064
- **Semester:** Spring 2026

The three implementations document the progressive development of a Python application throughout a series of course assignments.
