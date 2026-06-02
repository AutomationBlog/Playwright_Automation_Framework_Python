# Playwright Automation Framework

This is an E2E automation framework using Playwright with Python for web UI automation and API testing, incorporating POM, Pytest, and Behave.

## Structure

- `pages/`: Page Object Model classes
- `tests/pytest/`: Pytest test scripts
- `tests/behave/`: Behave test scripts (not used, but structure)
- `utils/`: Utility classes for logging, Excel, JSON, browser actions, API
- `base/`: Base classes for Pytest and Behave
- `config/`: Configuration files
- `logs/`: Log files
- `reports/`: Test reports and screenshots
- `features/`: Behave feature files
- `features/steps/`: Behave step definitions
- `api/`: API test scripts

## Setup

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Install Playwright browsers:
   ```
   python -m playwright install
   ```

3. Create report directories (already done):
   ```
   mkdir reports\screenshots
   mkdir reports\videos
   ```

## Running Tests

### Pytest
```
python -m pytest tests/pytest/ --html=reports/pytest_report.html --self-contained-html -v
```

### Behave
```
behave features/ -v
```

For HTML report with Behave, you can use additional formatters if installed.

### API Tests
```
python -m pytest api/ --html=reports/api_report.html --self-contained-html -v
```

## Sample Test

The Amazon add to cart scenario is implemented in both Pytest and Behave.

- Pytest: `tests/pytest/test_amazon_add_to_cart.py`
- Behave: `features/amazon_add_to_cart.feature` with steps in `features/steps/amazon_steps.py`

## Features

- Page Object Model for maintainable code
- Separate base classes for Pytest and Behave
- Logging with file and console output
- HTML reports with screenshots
- Utility classes for Excel, JSON, browser actions, API calls
- Configuration management
- Sample web UI and API tests