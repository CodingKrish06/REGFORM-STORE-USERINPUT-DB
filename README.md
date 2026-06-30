# RegForm_Store_UserInput_DB (Django)

A simple registration form that stores submissions in SQLite.

## Requirements
- Python 3.x
- Django

## Setup (recommended)
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run
```bash
python manage.py migrate
python manage.py runserver
```

Open:
- Form: http://127.0.0.1:8000/
- Submissions list: http://127.0.0.1:8000/submissions/

## Tests
```bash
python manage.py test
```


