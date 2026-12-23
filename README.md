# SauceDemo Selenium Automation Tests

## Project Overview

This project automates the SauceDemo shopping workflow using Python, Selenium WebDriver, and pytest.

The test script (`saucedemo_complete_test.py`) reads login credentials and customer details from an Excel workbook, then runs login and shopping/checkout tests in Chrome.

## Features

- Reads login data from an Excel workbook.
- Performs parameterized login tests with pytest.
- Adds Sauce Labs Backpack and Fleece Jacket to the cart.
- Opens the cart and continues shopping.
- Adds Sauce Labs Onesie.
- Completes the checkout form.
- Verifies the order confirmation message.
- Returns to the products page and logs out.
- Uses explicit waits to wait for page elements.

## Project Files

```text
project-folder/
├── saucedemo_complete_test.py
├── saucedemo_username_password.xlsx
├── requirements.txt
└── README.md
```

The Excel workbook must be named `saucedemo_username_password.xlsx` and placed in the same directory as the test script.

## Excel Test Data Format

Create an Excel workbook with these two sheets:

### 1. Login

| Username | Password |
|---|---|
| standard_user | secret_sauce |
| locked_out_user | secret_sauce |

Add the test data starting from row 2. The script reads columns A and B.

### 2. Customer_details

| First Name | Last Name | Postal Code |
|---|---|---|
| John | Doe | 600001 |

Add the test data starting from row 2. The script reads columns A, B, and C.

Use test credentials and data appropriate for the SauceDemo test site.

## Prerequisites

- Python 3.9 or later
- Google Chrome installed
- Internet connection
- The Excel test-data workbook described above

Selenium 4 can use Selenium Manager to obtain/manage a compatible ChromeDriver in typical setups, so a separate manual ChromeDriver installation is usually not required.

## Installation

Open a terminal in the project directory.

### 1. Create a virtual environment (recommended)

**Windows PowerShell:**

```powershell
python -m venv venv
.env\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this for the current terminal session and activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run the Tests

Run all tests:

```powershell
pytest -v -s saucedemo_complete_test.py
```

Run only the login test:

```powershell
pytest -v -s saucedemo_complete_test.py::test_login
```

Run only the customer checkout test:

```powershell
pytest -v -s saucedemo_complete_test.py::test_customer
```

The `-s` option displays the script's `print()` output in the terminal.

## Important Notes

- The script currently uses `time.sleep()` in a few places. Explicit waits are generally more reliable and can be used instead.
- The current test functions catch broad exceptions and print them. Because exceptions are caught, pytest may report a test as passed even when an operation failed. For reliable test reporting, let unexpected exceptions raise or use assertions and pytest failure reporting.
- The login test prints a success message when the URL contains `inventory.html`; it does not currently assert that every login case succeeds.
- The checkout test expects the checkout overview URL to contain `checkout-step-two.html` and the confirmation heading to equal `Thank you for your order!`.
- The script expects the workbook to exist in the current working directory. Run pytest from the project directory.
- The script uses Chrome. To use another browser, the WebDriver setup must be changed.
- Keep credentials and personal test data out of public repositories.

## Troubleshooting

### `ModuleNotFoundError`

Activate the project's virtual environment and install dependencies:

```powershell
pip install -r requirements.txt
```

### Excel workbook or sheet not found

Check that `saucedemo_username_password.xlsx` is in the project directory and that its sheet names are exactly:

- `Login`
- `Customer_details`

### ChromeDriver or browser startup error

Update Google Chrome and Selenium:

```powershell
pip install --upgrade selenium
```

Then try running the tests again.

## Test Target

- Website: https://www.saucedemo.com/
- Automation: Selenium WebDriver
- Test runner: pytest
- Test data: Excel workbook read using openpyxl
