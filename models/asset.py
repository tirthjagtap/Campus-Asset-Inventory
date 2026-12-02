
# Asset class to store laboratory equipment details

class Asset:

    def __init__(self, asset_id, name, category, purchase_date, condition, status="Available"):
        # Store the details of the asset
        self.asset_id = asset_id
        self.name = name
        self.category = category
        self.purchase_date = purchase_date
        self.condition = condition
        self.status = status

    # Display asset details in a readable format
    def __str__(self):
        return (
            f"Asset ID: {self.asset_id}\n"
            f"Name: {self.name}\n"
            f"Category: {self.category}\n"
            f"Purchase Date: {self.purchase_date}\n"
            f"Condition: {self.condition}\n"
            f"Status: {self.status}"
        )
