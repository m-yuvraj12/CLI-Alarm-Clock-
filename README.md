CLI Alarm Clock ⏰
A robust, lightweight command-line alarm clock application built with Python. Designed as a technical assessment to demonstrate clean architecture, error handling, and user experience within a constrained build time.

Table of Contents
Engineering Decisions
Features
Installation
Usage
Architecture
Future Roadmap
Engineering Decisions
Given the 30-minute time constraint for this exercise, the following trade-offs were made to prioritize code quality and robustness over feature quantity:

Flexible Input Parsing:The application supports both absolute 24-hour time (14:30) and relative time (10m, 30s). This decision significantly improves the "Developer Experience" (DX), as setting a quick timer is a common CLI use case.
Cross-Platform Audio Strategy:Instead of relying on complex audio libraries or external assets, the application uses a tiered approach to audio:
Primary: Attempts to play an MP3 via playsound library (if available).
Fallback: Automatically reverts to native system beeps (winsound on Windows, ASCII Bell on Linux/Mac) if the audio file is missing or the library fails. This ensures the alarm always makes noise.
Class-Based Design:Logic is encapsulated within an AlarmClock class rather than a procedural script. This separates state management from the CLI interface, making the code easier to test (Dependency Injection) and extend (e.g., adding a snooze feature later would require minimal refactoring).
Graceful Error Handling:The application handles invalid time formats, past times, and keyboard interrupts (Ctrl+C) cleanly, providing clear error messages to the user rather than stack traces.
Features
Absolute Time Setting: Set alarms for specific times (e.g., 14:30).
Relative Time Setting: Set alarms relative to now (e.g., 10m, 30s).
Custom Messages: Add a custom label to your alarm.
Safe Cancellation: Cancel a running alarm cleanly with Ctrl+C.
Cross-Platform: Works on Windows, macOS, and Linux terminals.
Installation
Prerequisites
Python 3.6 or higher.
Setup
Clone the repository:
git clone https://github.com/yourusername/alarm-clock.gitcd alarm-clock
Create a Virtual Environment (Recommended):
bash

# macOS/Linux
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
Install Dependencies:
Note: The app works without these dependencies using system beeps, but installing them enables MP3 playback.
bash

pip install -r requirements.txt
Usage
Run the application from your terminal using the python command.

Examples
Set an alarm for a specific time (24-hour format):

bash

python main.py 14:30
Set a timer for 10 minutes from now:

bash

python main.py 10m
Set a timer for 30 seconds from now:

bash

python main.py 30s
Set an alarm with a custom message:

bash

python main.py 09:00 -m "Team Standup"
Cancel a running alarm:
Press Ctrl + C in the terminal.

Architecture
The application is built with a separation of concerns:

main.py: Handles CLI argument parsing (argparse) and acts as the entry point.
AlarmClock Class: Manages the core logic:
set_alarm(): Parses time strings using datetime and handles relative/absolute logic.
start(): Manages the countdown loop and checks against the current system time.
_trigger_alarm(): Handles the audio/visual alert execution.
This structure ensures that the business logic is decoupled from the user interface layer.

Future Roadmap
With more time, the following features would add value:

Snooze Functionality: Allow the user to press a key (e.g., 'S') to snooze the alarm for 5 minutes rather than killing the process.
Recurring Alarms: Support flags for daily/weekly alarms (e.g., --repeat daily).
Configuration File: Allow users to set default tones or snooze lengths in a .env or config file.
Unit Tests: Add pytest tests to cover time parsing logic and edge cases (like setting an alarm for the next day).


Author
Yuvraj
