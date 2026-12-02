
# Functions to validate user input

from datetime import datetime


# Check whether a field is empty
def validate_empty(value):

    # Check whether the value is text
    if not isinstance(value, str):
        return False

    # Check whether the text contains only spaces
    if not value.strip():
        return False

    return True


# Check whether a date is valid
def validate_date(date_value):

    try:
        # Check the date format DD-MM-YYYY
        datetime.strptime(date_value, "%d-%m-%Y")
        return True

    except (ValueError, TypeError):
        return False


# Validate all asset details
def validate_asset(asset_id, name, category, purchase_date, condition):

    # Check whether any field is empty
    if not all([
        validate_empty(asset_id),
        validate_empty(name),
        validate_empty(category),
        validate_empty(purchase_date),
        validate_empty(condition)
    ]):
        return False

    # Check whether the purchase date is valid
    if not validate_date(purchase_date):
        return False

    return True


# Validate transaction dates
def validate_transaction(issue_date, expected_return_date):

    # Check whether both dates are valid
    if not validate_date(issue_date):
        return False

    if not validate_date(expected_return_date):
        return False

    # Convert dates into date objects
    issue = datetime.strptime(issue_date, "%d-%m-%Y")
    expected = datetime.strptime(expected_return_date, "%d-%m-%Y")

    # Check that the return date is not before the issue date
    if expected < issue:
        return False

    return True
