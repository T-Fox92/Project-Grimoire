# Project-Grimoire
Project Grimoire is a modular text adventure game designed with maintainability and extensibility in mind. Its content creation system allows users to develop adventures that can be validated and submitted for integration into the game without modifying its source code.

## Features

- Character creation

- Turn-based combat and adventure exploration

- Save and load game progress

- User-created adventure areas

- Scene creation and connections

- Adventure validation and JSON submission

- Anonymous or credited content submissions

## Requirements

- Python 3.10 or newer

- Git (for cloning the repository)

The application uses only Python's standard library. No additional packages are required to run the game.

## Getting Started

The commands in this README should be entered into a terminal (command-line interface).

On Linux, you can open a terminal using your desktop environment's application menu or the keyboard shortcut ```Ctrl + Alt + T.```

On Windows, you can use Windows Terminal, PowerShell, or Command Prompt.

Unless otherwise specified, run all commands from the Project-Grimoire project root directory (the folder containing main.py).

Commands are shown in code blocks. Copy the command and paste it into your terminal, then press Enter to execute it.

## Installation

1. Clone the repository:

```bash
git clone https://github.com/T-Fox92/Project-Grimoire.git
```

2. Navigate into the project directory:

```bash
cd Project-Grimoire
```

### Running the Application

Run the following command from the project root:

```bash 
python main.py
```

If python is not recognized, try using python3 instead.

### Running Tests

The test suite uses pytest. Install it if it is not already available:

```bash 
python -m pip install pytest
```

To run the test suite:

```bash
python -m pytest -v
```

## Project Structure

The project is organized into modular components, separating user interface, character management, adventure management, save-game management, and submission validation.

### User-Generated Content

Created adventures are validated and exported as JSON files into the ```pending_submissions/``` directory. These submissions are intended for review before being incorporated into the game.

## Development

Project Grimoire is developed as part of CS 2450: Software Engineering at Southern Utah University.
