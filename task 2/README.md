# AlphaBot — CodeAlpha AI Internship FAQ Chatbot

AlphaBot is a production-quality, retrieval-based chatbot designed to answer questions regarding the CodeAlpha Internship program. Using natural language processing (NLP) techniques, AlphaBot computes matching scores to retrieve the best answer from an offline database.

## Overview
AlphaBot uses TF-IDF (Term Frequency-Inverse Document Frequency) vectorization and cosine similarity to index and search a custom-curated FAQ dataset. It includes conversational state management for context-aware follow-up answers and has a premium dark/light UI dashboard.

## Features
*   **Intelligent FAQ Retrieval**: Uses standard TF-IDF and cosine similarity to match user queries with stored question-answer pairs.
*   **Contextual Memory**: Detects follow-up keywords and uses session storage to answer relative questions (e.g. "Why?", "What next?", "Explain more") within the same thread context.
*   **Modern Premium Dashboard**:
    *   Dark / Light Theme Toggle.
    *   Chat History Export (downloads conversation history as a text file).
    *   Clear Chat History.
    *   Quick Ask chips for common queries (e.g. "What is CodeAlpha?", "GitHub", "Submission", etc.).
    *   Typing indicator and timestamp for messages.
    *   Direct copy button on bot responses.
*   **Database Expansion Scripts**:
    *   `append_faq.py`: Appends custom FAQ entries.
    *   `append_greetings.py`: Inserts conversational greetings and identity responses.
    *   `append_typos.py`: Adds variations of common typos for increased robustness.

## Tech Stack
*   **Backend**: Python, Flask
*   **Scientific Computing & ML**: Pandas, NumPy, Scikit-learn
*   **Frontend**: HTML5, CSS3 (Poppins fonts & FontAwesome icons), JavaScript (Vanilla ES6)

## Folder Structure
```
task 2/
├── static/
│   ├── script.js          # Chatbot logic, AJAX fetch, theme, and export handlers
│   └── style.css          # Premium glassmorphic interface stylesheet
├── templates/
│   └── index.html         # Main chatbot application interface
├── .gitignore             # Git exclusion settings
├── app.py                 # Main Flask server and NLP computation pipeline
├── append_faq.py          # Script to append standard FAQs
├── append_greetings.py    # Script to append greetings
├── append_typos.py        # Script to append typos to dataset
├── faq_data.csv           # FAQ QA Pair Database (495 entries)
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
    cd "task 2"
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
4.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## How to Run
Start the Flask application:
```bash
python app.py
```
Open your browser and navigate to `http://127.0.0.1:5000/`.

## Example Usage
1.  Type a question like `"How many tasks do I need to complete?"` and click send.
2.  AlphaBot will output the matched answer along with similarity metadata.
3.  Type a follow-up query like `"why?"` or `"explain more"`. The bot remembers your context and responds with details.
4.  Use **Quick Ask** chips in the sidebar for instant retrieval.
5.  Click the **Export Chat** button in the header to download a `.txt` transcription of the chat.

## Future Improvements
*   Replace TF-IDF with transformer-based embeddings (e.g., Sentence-Transformers).
*   Add automated dataset synching via Google Sheets or a SQL Database.
*   Integrate a web-scraping fallback when similarity is below the threshold.

## License
Distributed under the MIT License. See `LICENSE` for details.

## Author
CodeAlpha Intern
