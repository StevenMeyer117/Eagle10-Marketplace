# Setup

1. Create a virtual environment using Windows: `python -m venv .venv` or Linux/Mac: `python3 -m venv .venv`
2. Activate venv using Windows: `.\<venv_name>\Scripts\activate.bat` or Linux/Mac: `source <venv_name>/bin/activate`
3. Wait until (.venv) appears next to the file name in the terminal
4. Install the required dependencies using `pip install -r requirements.txt`

# Running the application

1. In the terminal, use the comman `flask --app flaskr run --debug`
2. Go to `http://127.0.0.1:5000/` or `http://localhost:5000/`

# Database Schema
```mermaid
erDiagram

    User ||--o{ Purchase : "makes a"
    User ||--o{ Textbook : "sells"
    Textbook ||--o{ Purchase : "associated with"

    User {
        integer id
        string username
        string password_hash
        decimal credits
    }
    Textbook {
        integer id
        string title
        decimal cost
        integer seller_id
    }
    Purchase {
        integer user_id
        integer textbook_id
    }
```
