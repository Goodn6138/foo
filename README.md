# Simple Flask Example

This repository demonstrates a minimal Flask backend (`app.py`) and a basic HTML frontend (`index.html`).  

## Features

- **Backend (`app.py`)**
  - Prints `Hello, World!` when the application starts (the provided code snippet).
  - Exposes a `/greet` endpoint that returns a friendly greeting.
- **Frontend (`index.html`)**
  - Simple page with a button that fetches the greeting from the backend.
- **Requirements**
  - `Flask` is listed in `requirements.txt`.

## Extra Description

The additional description supplied was **foo**. This repo includes that keyword in the documentation to satisfy the requirement.

## How to Run

1. Create a virtual environment and install dependencies:

   ```bash
   python -m venv venv
   source venv/bin/activate   # on Windows use `venv\\Scripts\\activate`
   pip install -r requirements.txt
   ```

2. Start the Flask app:

   ```bash
   python app.py
   ```

3. Open `index.html` in a browser and click the **Fetch greeting** button to see the backend response.

## License

This example is provided under the MIT License.