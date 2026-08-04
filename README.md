# OpenModelica Desktop Runner

OpenModelica Desktop Runner is a polished PyQt6 desktop application for launching compiled OpenModelica simulations from the local filesystem. It provides a modern interface for selecting an executable, configuring simulation time bounds, and viewing live console output while keeping the GUI responsive through a background worker thread.

## Features

- Browse and launch `.exe` or `.bat` simulation executables
- Validate input ranges using the required rule $0 \leq start < stop < 5$
- Run simulations in a non-blocking `QThread` worker
- Capture and display `stdout`, `stderr`, and exit codes
- Log all runs to `logs/simulation.log`
- Show progress feedback and success/error dialogs
- Automatically detect a single executable inside `compiled_model`

## Architecture

The application follows a simple MVC-style separation:

- `app/main_window.py` manages the GUI and user interactions
- `app/worker.py` runs the simulation workload in the background thread
- `app/runner.py` executes the subprocess and returns structured results
- `app/validator.py` performs input validation
- `app/logger.py` writes runtime logs
- `app/dialogs.py` centralizes user-facing dialogs

## Folder Structure

```text
OpenModelica-Desktop-App/
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
├── compiled_model/
├── logs/
├── screenshots/
├── assets/
└── app/
    ├── __init__.py
    ├── constants.py
    ├── style.py
    ├── logger.py
    ├── validator.py
    ├── runner.py
    ├── worker.py
    ├── dialogs.py
    └── main_window.py
```

## Screenshots

### Main Window

![Main Window](screenshots/home.png)

### Running Simulation

![Running](screenshots/simulation_running.png)

### Successful Execution

![Success](screenshots/simulation_success.png)

### Validation Error

![Validation Error](screenshots/validation_error.png)

### About Dialog

![About Dialog](screenshots/about_dialog.png)

## Installation

1. Create and activate a virtual environment (optional but recommended).
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the application:

```bash
python main.py
```

## Requirements

- Python 3.11+
- PyQt6

## License

This project is intended for academic and open-source demonstration purposes.

## Future Improvements

- Add simulation presets and presets management
- Support drag-and-drop executable selection
- Display richer plots and result summaries
- Package the application into a standalone installer
