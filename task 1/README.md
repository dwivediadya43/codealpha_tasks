# VerbaVERSE — Professional AI-Powered Language Translation Tool

VerbaVERSE is a production-quality, responsive web application interface designed for real-time translation across 11 major global languages. It features a curated, modern aesthetic with robust error handling and fluid interactions.

## Overview
This project provides a clean, web-based translation interface that leverages a Python Flask backend and the Google Translate API (via the `googletrans` package) to deliver rapid translation of user input.

## Features
*   **Multi-Language Translation**: Seamlessly translate between 11 languages (English, Hindi, Spanish, French, German, Chinese, Japanese, Tamil, Telugu, Arabic, Korean).
*   **Character Counter**: A real-time character input count.
*   **Swap Languages**: Quickly swap source and target languages and their layouts with a single click.
*   **Copy-to-Clipboard**: Instantly copy translations with a visual click interaction.
*   **Robust Validation**: Checks for empty inputs, identical source-target configurations, and translation API errors gracefully.

## Tech Stack
*   **Backend**: Python, Flask
*   **Frontend**: HTML5, CSS3 (Vanilla), JavaScript (Vanilla ES6)
*   **Translation Library**: `googletrans==4.0.0-rc1`

## Folder Structure
```
task 1/
├── static/
│   └── style.css          # Modern, premium CSS layout and styling
├── templates/
│   └── index.html         # Main web portal interface & JavaScript handlers
├── .gitignore             # Configured Git exclusion patterns
├── app.py                 # Flask server backend
├── LICENSE                # MIT License
├── README.md              # Detailed documentation
└── requirements.txt       # Project dependencies
```

## Installation

### Prerequisites
*   Python 3.8 or higher installed on your system.

### Steps
1.  Navigate to the project root:
    ```bash
    cd "task 1"
    ```
2.  Set up a virtual environment:
    ```bash
    python -m venv venv
    ```
3.  Activate the virtual environment:
    *   **Windows (PowerShell)**:
        ```powershell
        .\venv\Scripts\Activate.ps1
        ```
    *   **macOS / Linux**:
        ```bash
        source venv/bin/activate
        ```
4.  Install the required dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## How to Run
Start the development server:
```bash
python app.py
```
Open your browser and navigate to `http://127.0.0.1:5000/`.

## Example Usage
1.  Select **Source Language** (e.g. English) and **Target Language** (e.g. Japanese).
2.  Type a phrase like `"Welcome to the AI Internship!"` into the input workspace.
3.  Click the **Translate** button.
4.  View the translated text inside the output box, and click **Copy translated text** to copy it.

## Future Improvements
*   Integration with premium APIs (e.g., DeepL, OpenAI GPT-4o-mini).
*   Add speech-to-text input (microphone support) and text-to-speech outputs.
*   Persistent translation history using LocalStorage or DB.

## License
Distributed under the MIT License. See `LICENSE` for details.

## Author
CodeAlpha Intern
