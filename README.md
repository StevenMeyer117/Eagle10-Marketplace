## Project History and Attribution

Eagle10 was developed as a collaborative student software engineering project at Indiana University. This repository is a portfolio copy of the original project hosted on Indiana University's GitHub Enterprise platform.

The repository preserves the source code, commit history, and an archive of the original pull requests, including discussions and code reviews. However, it is not a complete reproduction of the original GitHub environment. Some project management records, issue tracking information, and GitHub Actions execution history are not included.

**[View the Original Pull Request Archive](docs/development-history/pull-requests.md)**

The archived pull requests document the team's collaborative development process, including contributions, reviews, testing, and implementation decisions.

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
