# Sprint_5

UI test automation project for Yandex Practicum.

## Project description

Automated tests for the website https://qa-desk.education-services.ru/

## Test scenarios

- Successful registration
- Registration with an invalid email
- Registration with an existing user
- Successful login
- Successful logout
- Ad creation without authorization
- Ad creation with authorization

## Tools

- Python
- Selenium
- Pytest
- Google Chrome

## Project files

- `locators.py` — locators
- `conftest.py` — fixtures
- `tests/` — test files
- `requirements.txt` — dependencies

## Running tests

Install dependencies:

`pip install -r requirements.txt`

Run tests:

`python -m pytest tests/ -v`