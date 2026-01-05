# Sanskrit Smart Reader

This is a simple web application for reading and analyzing Sanskrit texts. It provides tools for splitting compound words (sandhi), looking up the meaning and grammatical analysis of words, and an interactive reader.

## Features

*   **Sandhi Splitting**: Splits Sanskrit compound words into their constituent parts.
*   **Morphological Analysis**: Provides detailed grammatical information for each word.
*   **Dictionary Lookup**: Shows dictionary definitions for words.
*   **Interactive Text Reader**: Allows users to click on words in a text to get their analysis.
*   **Text Parser**: Users can paste their own Sanskrit text and get a word-by-word analysis.

## How it Works

The application is built with a Python Flask backend and a simple HTML/JavaScript frontend.

### Backend (`app.py`)

The Flask server provides two API endpoints:

*   `/split`: Takes a Sanskrit word as input and returns the sandhi split if it's a compound word.
*   `/meaning`: Takes a word as input and returns its morphological analysis and dictionary meaning.

The backend uses the `process_sanskrit` library (which is not included in this repository) to perform the linguistic analysis.

### Frontend

The frontend consists of three HTML pages:

*   `index.html`: The main page of the application. It contains the interactive reader and a search bar. It uses both the `/split` and `/meaning` endpoints.
*   `text_parser.html`: A page where users can paste their own Sanskrit text. It tokenizes the text and provides analysis for each word using the `/meaning` endpoint.
*   `about.html`: A static page with information about the application.

The frontend code has been improved to be more robust and secure. The following changes have been made:
*   **XSS Protection**: All user-provided input is sanitized to prevent cross-site scripting (XSS) attacks.
*   **Improved Tokenization**: The text processing logic has been improved to better handle punctuation.
*   **External Sanitization Script**: A new file, `sanitize.js` has been introduced to protect against XSS attacks.

## Setup

1.  Install the required Python libraries:
    ```
    pip install Flask sanskrit_parser
    ```
2.  Run the Flask server:
    ```
    python app.py
    ```
3.  Open `index.html` in your web browser.
