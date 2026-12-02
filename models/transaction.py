
# Transaction class to store asset issue details

class Transaction:

    def __init__(self, asset_id, borrower_name, issue_date, expected_return_date):

        # Store the transaction details
        self.asset_id = asset_id
        self.borrower_name = borrower_name
        self.issue_date = issue_date
        self.expected_return_date = expected_return_date

    # Display transaction details in a readable format
    def __str__(self):
        return (
            f"Asset ID: {self.asset_id}\n"
            f"Borrower Name: {self.borrower_name}\n"
            f"Issue Date: {self.issue_date}\n"
            f"Expected Return Date: {self.expected_return_date}"
        )
