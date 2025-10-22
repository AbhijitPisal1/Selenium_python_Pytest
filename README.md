# Selenium Python Pytest Automation Repository
Welcome to the **Selenium_python_Pytest Repository**. This repository is designed to help beginners understand **Selenium**, **Pytest**, and **Python** for test automation. It provides a hands-on approach to learning by combining Python programming knowledge with practical test automation techniques using the Page Object Model (POM) and data-driven testing.

## Table of Contents
1. [Repository Overview](#repository-overview)
2. [Technologies Used](#technologies-used)
3. [Installation Instructions](#installation-instructions)
4. [Folder Structure](#folder-structure)
   - [Selenium Basics](#selenium-basics)
   - [Pytest Demo Tests](#pytest-demo-tests)
   - [Page Objects (POM)](#page-objects-pom)
   - [End-to-End Tests](#end-to-end-tests)
   - [Test Data](#test-data)
   - [Utilities](#utilities)
5. [Contributing](#contributing)
6. [License](#license)
7. [Acknowledgments](#acknowledgments)

## Repository Overview

This repository is an excellent starting point for beginners who wish to learn test automation using **Selenium WebDriver** and **Pytest** in Python. The repository demonstrates core concepts such as test structuring, Page Object Model (POM), data-driven testing, waits, alerts, dropdowns, browser navigation, and more. It also serves as a foundation for building scalable and maintainable automation frameworks.

## Technologies Used

- **Python 3.8+** (Required for running the repository)
- **Selenium WebDriver** (Browser automation tool)
- **Pytest** (Testing framework)
- **JSON** (For test data)
- **HTML Reports** (via pytest plugins like pytest-html)

## Installation Instructions

To get started with this repository on your local machine, follow the steps below:

### Prerequisites:
1. **Python 3.8+**: Make sure you have Python 3.8 or above installed on your system.
2. **Git Bash**: You will need **Git Bash** (or any other terminal of your choice) to clone the repository.
3. **IDE**: You can use **PyCharm**, **VSCode**, or any preferred Python IDE.

### Steps to Clone and Set Up:
```plaintext
1.	**Clone the repository**:
   git clone https://github.com/AbhijitPisal1/Selenium_python_Pytest.git
   cd Selenium_python_Pytest
2.	Set up a Python virtual environment (Optional but recommended):
3.	python3 -m venv venv  # Create a virtual environment
4.	source venv/bin/activate  # Activate the virtual environment (Linux/Mac)
5.	venv\Scripts\activate  # Activate the virtual environment (Windows)
6.	Install the required dependencies:
7.	pip install -r requirements.txt
```
This will install all necessary packages, including Selenium, Pytest, and other dependencies.

## Folder Structure
The repository is organized into several folders to help you learn and practice different aspects of Python and Test Automation using Pytest and Selenium. Here’s a breakdown of the folder structure:

1. SeleniumBasics:
A collection of Selenium automation scripts demonstrating core Selenium WebDriver concepts like browser actions, alerts, window handling, iframes, scrolling, and more.

2. pytest_demo:
Contains test files demonstrating usage of **Pytest** for test case organization, reporting, and validation. Also includes `report.html` for test reports.

3. PageObjects (POM):
Implements the **Page Object Model** design pattern using separate classes for different web pages like `login.py`, `checkout.py`, and `shop.py`.

4. tests:
Includes end-to-end test scripts that integrate data-driven testing and the Page Object Model. These tests demonstrate complete user workflows like purchasing products on a sample e-commerce site.

5. data:
Contains supporting test data files such as `testData.json` for data-driven testing and `dataExplain.txt` for reference or documentation.

6. utils:
Includes utility modules like `browserUtils.py` which encapsulate reusable browser-related helper methods.

7. Root Files:
- `conftest.py`: Pytest configuration and fixtures setup.
- `pytest.ini`: Pytest configuration file to define markers, paths, etc.

## Contributing

We welcome contributions! If you'd like to contribute, follow these steps:

1. **Fork the repository**: Create a fork of the repository to your own GitHub account.
2. **Clone your fork**: Clone the forked repository to your local machine.
3. **Create a branch**: Make changes in a new branch for clarity and separation of concerns.
   ```plaintext
   git checkout -b feature/your-feature
   ```
4. **Commit changes**: After making the necessary changes, commit them with a meaningful commit message.
   ```plaintext
   git add .
   git commit -m "Added new feature"
   ```
5. **Push changes**: Push your changes to your forked repository.
   ```plaintext
   git push origin feature/your-feature
   ```
6. **Create a Pull Request**: Go to your forked repository on GitHub and create a Pull Request to merge your changes into the main repository.

Please ensure to follow the repository's coding standards and test your changes before submitting a PR.

## License

This project is not licensed. All rights are reserved by the author. You are welcome to fork, study, and contribute to this repository but please refrain from using or distributing it without permission.

## Acknowledgments
•	Special thanks to the Selenium community for developing a powerful browser automation tool.  
•	Thanks to the Pytest community for a simple yet powerful testing framework.  
•	This repository is created to help beginners learn and get hands-on experience with test automation using Python.

Feel free to reach out if you have any questions or need further clarification. Happy learning and automating!
