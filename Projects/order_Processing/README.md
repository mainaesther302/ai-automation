# Order Processing System

## Overview

A Python-based order processing system built to practise core software engineering concepts. The application collects customer and product information, calculates order totals, applies discounts, validates inputs, handles errors, and records activities using logging.

## Features

- Customer information collection.
- Order total calculation.
- Discount calculation.
- Input validation for prices, quantities, and discount percentages.
- Exception handling for invalid inputs.
- Custom exception handling.
- Logging of order activities and errors.
- Automated unit testing using pytest.

## Technologies Used

- Python 3
- Pytest
- Python Logging Module

## Project Structure

```text
order_processing/
│
├── functions.py
├── main.py
├── exceptions.py
├── custom_exceptions.py
├── logger.py
├── test_functions.py
├── order_processing.log
└── README.md
```

## How to Run

1. Clone the repository.
2. Navigate to the project directory.
3. Activate your Python virtual environment.
4. Run the application:

```bash
python main.py
```

## Running Tests

Run the automated tests using:

```bash
python -m pytest test_functions.py -v
```

## Concepts Practised

- Python functions and modular programming.
- Input validation.
- Exception handling.
- Custom exceptions.
- Logging.
- Automated testing with pytest.

## Learning Project

This project is part of my practical Python and AI Automation engineering learning journey. It demonstrates my progress in building reliable, reusable, and testable Python applications.

**Author:** Esther Maina  
**GitHub:** [mainaesther302](https://github.com/mainaesther302)