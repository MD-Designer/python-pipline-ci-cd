# Python Product Management – CI/CD Pipeline

A simple Python-based Product Management application built to practice Python fundamentals, object-oriented programming, automated testing, code quality checks, and CI/CD workflows using GitHub Actions and Docker.

## Features

- Create and manage products.
- Track product prices and stock quantities.
- Sell products and update inventory.
- Restock products.
- Apply discounts with validation.
- Display product information.
- Interactive command-line interface.

## Tech Stack

- **Python 3.10+**
- **Pytest** – Automated testing
- **Ruff** – Code linting
- **Docker** – Containerization
- **GitHub Actions** – CI automation

## Project Structure

```text
python-pipline-ci-cd/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── product_management/
│   ├── __init__.py
│   ├── main.py
│   └── product.py
│
├── tests/
│   └── test_product.py
│
├── .dockerignore
├── Dockerfile
├── requirements.txt
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/MD-Designer/python-pipline-ci-cd.git
cd python-pipline-ci-cd
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the application

```bash
python -m product_management.main
```

## Running Tests

Run the automated test suite:

```bash
python -m pytest -v
```

Generate a JUnit XML test report:

```bash
python -m pytest -v --junitxml=test-report.xml
```

## Code Quality

Run Ruff to check code quality:

```bash
python -m ruff check .
```

Automatically fix supported issues:

```bash
python -m ruff check . --fix
```

## Docker

Build the Docker image:

```bash
docker build -t product-management:latest .
```

Run the container:

```bash
docker run -it --rm product-management:latest
```

## CI Pipeline

This project uses GitHub Actions to automate code validation and Docker image building.

### Workflow Features

- **Push Trigger:** Runs the pipeline when changes are pushed to the main branch.
- **Pull Request Trigger:** Validates code when a pull request targets the main branch.
- **Dependency Caching:** Uses pip caching to reduce dependency installation time.
- **Matrix Testing:** Runs automated checks across Python 3.10, 3.11, and 3.12.
- **Linting:** Uses Ruff to detect code quality issues.
- **Automated Testing:** Runs the test suite with Pytest.
- **Test Reports:** Generates and uploads JUnit XML reports as GitHub Actions artifacts.
- **Docker Build:** Builds a Docker image after all matrix test jobs succeed.

### Pipeline Flow

```text
Push / Pull Request
        |
        v
  Install Dependencies
        |
        v
   Ruff Linting
        |
        v
  Pytest (Python Matrix)
   /      |       \
 3.10    3.11     3.12
   \      |       /
        v
 Upload Test Reports
        |
        v
    Docker Build
```

## Project Goals

This repository is a hands-on learning project focused on:

- Python object-oriented programming.
- Writing and maintaining automated tests.
- Improving code quality with linting tools.
- Understanding GitHub Actions workflows.
- Implementing CI automation.
- Working with Docker containers.
- Learning practical CI/CD concepts.

## Author

**MD-Designer**

GitHub: [MD-Designer](https://github.com/MD-Designer)
