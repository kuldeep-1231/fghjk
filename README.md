# Student Marks Manager

A Python-based Student Marks Manager that allows users to manage student records through a command-line interface and REST API.

## Features

- Add, view, search, update and delete student records.
- Calculate total marks and percentage.
- Determine pass/fail results.
- Find class topper(s), including tied toppers.
- Store student data in a JSON file.
- Validate input using Pydantic.
- Handle errors using appropriate HTTP status codes.

## Technologies Used

- Python
- FastAPI
- Pydantic
- JSON
- Uvicorn

## Project Structure

- `main.py` – FastAPI application and API endpoints.
- `cli_main.py` – Command-line application.
- `functions.py` – Student management and calculation functions.
- `models.py` – Pydantic data models.
- `students.json` – Student data storage.

## Installation and Setup

1. Clone the repository:

   git clone https://github.com/kuldeep-1231/fghjk.git

2. Navigate to the project folder:

   cd Day-1

3. Create and activate a virtual environment (optional but recommended).

4. Install dependencies:

   pip install -r requirements.txt

## Running the Application

Start the FastAPI server:

python -m uvicorn main:app --reload

Open the interactive API documentation:

`http://127.0.0.1:8000/docs`

## API Endpoints

| Method    |  Endpoint                | Description          |
|   ----    |       -------            |     --------         |
| POST      |     `/students`          | Add a student        |
| GET       |     `/students`          | View all students    |
| GET       | `/students/{roll_no}`    | View a student       |
| PUT       | `/students/{roll_no}`    | Update a student     |
| DELETE    | `/students/{roll_no}`    | Delete a student     |
| GET       | `/students/toppers`      | View class topper(s) |

## Testing

The API endpoints were manually tested using Postman, including valid inputs, invalid inputs, duplicate roll numbers and missing student records.