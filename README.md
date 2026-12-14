# Restaurant Management System

## Introduction

This project is a Python application developed for the Software Development course at HAMK University of Applied Sciences. It extends an existing MySQL Restaurant Management database into a Streamlit interface for managing customer records. The work follows the course's weekly activities and focuses on a manageable customer CRUD workflow.

## Purpose and Intended Users

The application is intended for restaurant staff who need to add, retrieve, update, and delete customer records. Python handles application logic, Streamlit provides the user interface, and MySQL stores the data.

## Main Features

- **Create:** Add a customer with name, email, and phone number.
- **Read:** Retrieve customer records from MySQL. The current homepage does not display individual customer names; retrieval is also available through the Python modules.
- **Update:** Change an existing customer's details using their customer ID.
- **Delete:** Remove a customer by customer ID.
- **Validation:** Check customer inputs before database operations.
- **Error handling:** Show useful user messages and handle database exceptions.
- **Transactions:** Commit successful changes and roll back failed changes where implemented.

## Technologies and Requirements

- Python 3
- MySQL Server
- Streamlit
- MySQL Connector/Python
- python-dotenv
- pytest (automated tests)
- Ruff (code-quality checks)
- Git and GitHub (version control)
- DataGrip (optional MySQL administration tool used during development)

The Python packages and their versions are listed in `requirements.txt`.

## Project Structure

| File | Purpose |
| --- | --- |
| `app.py` | Streamlit interface and user messages |
| `db.py` | MySQL connection using environment configuration |
| `customer_operations.py` | Customer database operations |
| `validation.py` | Reusable customer input validation |
| `main.py` | Command-line customer retrieval demonstration |
| `test_validation.py` | Automated validation unit tests |
| `test_connection.py` | Earlier database connection exercise |
| `schema.sql` | Existing MySQL database structure, without customer records |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Excludes local secrets, virtual environments, and cache files |

## Database

The application uses the existing MySQL database named `restaurant_management`, with the `customers` table as its main managed entity. The database schema also includes the original restaurant-related tables and relationships. See `schema.sql` for the actual table definitions.

The customer fields used by the application are:

- `customer_id`: integer primary key, auto-increment
- `customer_name`: required text, up to 100 characters
- `email`: optional text, up to 100 characters
- `phone`: optional text, up to 20 characters

**Important:** The schema contains foreign-key relationships. Deleting a customer referenced by another record may be rejected by MySQL.

## Local Installation and Setup (macOS)

1. Install Python 3 and MySQL Server. Use DataGrip if desired to inspect the database.
2. Clone the repository and open its folder in VS Code:

   ```bash
   git clone https://github.com/SADNUVA08/restaurant-management-system.git
   cd restaurant-management-system
   ```

3. Create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. Install the required packages:

   ```bash
   python -m pip install -r requirements.txt
   ```

5. Ensure MySQL Server is running and the `restaurant_management` database exists. If setting up a new local database, review `schema.sql` before importing it. The schema does **not** include the original customer records.
6. Create a local `.env` file in the project root containing your own MySQL password:

   ```text
   MYSQL_PASSWORD=your_local_mysql_password
   ```

   The existing `db.py` uses `localhost`, the MySQL user `root`, and the database `restaurant_management`. Adjust local connection settings in `db.py` if your MySQL installation uses different values. Never commit `.env` or credentials to GitHub.

## Run the Application

From the project root, with `.venv` active:

```bash
streamlit run app.py
```

Open the local address shown in the terminal, usually `http://localhost:8501`.

Use the **Add Customer**, **Update Customer**, and **Delete Customer** forms. The interface shows a customer count without displaying individual customer names on the homepage.

To run the command-line retrieval example:

```bash
python main.py
```

## Testing and Code Quality

Run automated tests:

```bash
pytest -v
```

The Week 5 validation exercise reported **4 passed**, covering a valid customer ID, empty input, spaces-only input, and nonnumeric input. This is a recorded result from development, not a guarantee that every future revision passes. Re-run the tests after code changes.

Run the Ruff checks:

```bash
ruff check .
```

After import-formatting fixes, the recorded Ruff result was **All checks passed!** Re-run it after changes.

The customer CRUD functions have also been exercised manually through Streamlit and MySQL. Separate automated CRUD integration-test coverage has not yet been confirmed.

## Development Progress: Weeks 1–6

| Week | Work covered |
| --- | --- |
| **1: Planning** | Selected the Restaurant Management System, identified intended users and customer CRUD scope, and prepared project planning. Studied SDLC, Waterfall, Agile, and task planning. |
| **2: Python and MySQL** | Created the VS Code project and virtual environment, installed MySQL Connector, connected to the existing database, and retrieved customer rows with `SELECT` and `fetchall()`. |
| **3: Modules and Streamlit** | Separated database access and customer operations into modules, used `.env` for credentials, built the initial Streamlit interface, and committed code to GitHub. Reviewed DELETE code quality. |
| **4: Reliability** | Added reusable customer-ID validation, error messages, database exception handling, and rollback for failed operations. |
| **5: Testing and quality** | Added pytest validation tests (recorded result: 4 passed), ran Ruff, corrected import formatting, and obtained a clean lint result. |
| **6: Security review** | Studied confidentiality, integrity, availability, parameterized queries, credential protection, least privilege, safe error handling, testing, and CI/CD concepts. This was a self-study and review week, not a new feature implementation. |

## Version Control and Security Notes

- GitHub repository: https://github.com/SADNUVA08/restaurant-management-system
- Do not commit `.env`, passwords, or other secrets.
- `.gitignore` prevents newly untracked secrets from being added, but does not remove credentials already committed to Git history.
- Parameterized queries keep user-supplied values separate from SQL syntax.
- Use fictional customer data for coursework and demonstrations.

## Course Submission and Demonstration

The final repository should include application code, `schema.sql`, automated tests, `requirements.txt`, and this README. The demonstration should introduce the application, show its core CRUD functions, explain how Streamlit, Python, and MySQL work together, and briefly discuss testing and development challenges.

## Contributor

**Sadman Mondal**  

**Leya Lotifa**

**Fuad Hossain Akash**

HAMK University of Applied Sciences  
ICT (Robotics)
