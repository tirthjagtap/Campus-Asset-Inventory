
# Functions to manage campus assets

from models.asset import Asset
from storage.json_storage import load_data, save_data
from models.transaction import Transaction

# Add a new asset
def add_asset(asset_id, name, category, purchase_date, condition):

    # Load existing asset records
    records = load_data()

    # Check whether the asset ID already exists
    for record in records:
        if record["asset_id"] == asset_id:
            print("Error: Asset ID already exists!")
            return

    # Create a new asset object
    asset = Asset(asset_id, name, category, purchase_date, condition)

    # Convert the asset object into a dictionary
    asset_data = {
        "asset_id": asset.asset_id,
        "name": asset.name,
        "category": asset.category,
        "purchase_date": asset.purchase_date,
        "condition": asset.condition,
        "status": asset.status
    }

    # Add the new asset to the records
    records.append(asset_data)

    # Save updated records
    save_data(records)

    print("Asset added successfully!")


# Display all registered assets
def view_assets():

    # Load all asset records
    records = load_data()

    # Check whether any assets are available
    if not records:
        print("No assets found!")
        return

    # Display each asset
    for record in records:

        # Create an asset object from the saved record
        asset = Asset(
            record["asset_id"],
            record["name"],
            record["category"],
            record["purchase_date"],
            record["condition"],
            record["status"]
        )

        print("------------------------------")
        print(asset)


# Search for an asset using its ID
def search_asset(asset_id):

    # Load all asset records
    records = load_data()

    # Check each asset
    for record in records:

        # Compare the entered ID with the saved ID
        if record["asset_id"] == asset_id:

            # Create an asset object
            asset = Asset(
                record["asset_id"],
                record["name"],
                record["category"],
                record["purchase_date"],
                record["condition"],
                record["status"]
            )

            print("Asset found!")
            print("------------------------------")
            print(asset)
            return

    # Display a message if the asset does not exist
    print("Asset not found!")



# Update the details of an existing asset
def update_asset(asset_id, name, category, purchase_date, condition):

    # Load all asset records
    records = load_data()

    # Check each asset
    for record in records:

        # Find the asset using its ID
        if record["asset_id"] == asset_id:

            # Update the asset details
            record["name"] = name
            record["category"] = category
            record["purchase_date"] = purchase_date
            record["condition"] = condition

            # Save the updated records
            save_data(records)

            print("Asset updated successfully!")
            return

    # Display a message if the asset does not exist
    print("Asset not found!")



# Delete an asset using its ID
def delete_asset(asset_id):

    # Load all asset records
    records = load_data()

    # Check each asset
    for record in records:

        # Find the asset using its ID
        if record["asset_id"] == asset_id:

            # Prevent deletion of an issued asset
            if record["status"] == "Issued":
                print("Cannot delete an issued asset!")
                return

            # Remove the asset from the records
            records.remove(record)

            # Save the updated records
            save_data(records)

            print("Asset deleted successfully!")
            return

    # Display a message if the asset does not exist
    print("Asset not found!")


# Issue an asset to a borrower
def issue_asset(asset_id, borrower_name, issue_date, expected_return_date):

    # Load all asset records
    records = load_data()

    # Check each asset
    for record in records:

        # Find the asset using its ID
        if record["asset_id"] == asset_id:

            # Check whether the asset is already issued
            if record["status"] == "Issued":
                print("Asset is already issued!")
                return

            # Create a transaction object
            transaction = Transaction(
                asset_id,
                borrower_name,
                issue_date,
                expected_return_date
            )

            # Update the asset status
            record["status"] = "Issued"

            # Store the borrower and transaction details
            record["borrower_name"] = transaction.borrower_name
            record["issue_date"] = transaction.issue_date
            record["expected_return_date"] = transaction.expected_return_date

            # Save the updated records
            save_data(records)

            print("Asset issued successfully!")
            print("------------------------------")
            print(transaction)
            return

    # Display a message if the asset does not exist
    print("Asset not found!")



# Return an issued asset
def return_asset(asset_id):

    # Load all asset records
    records = load_data()

    # Check each asset
    for record in records:

        # Find the asset using its ID
        if record["asset_id"] == asset_id:

            # Check whether the asset is currently issued
            if record["status"] != "Issued":
                print("Asset is not currently issued!")
                return

            # Change the asset status to Available
            record["status"] = "Available"

            # Remove previous transaction details
            record.pop("borrower_name", None)
            record.pop("issue_date", None)
            record.pop("expected_return_date", None)

            # Save the updated records
            save_data(records)

            print("Asset returned successfully!")
            return

    # Display a message if the asset does not exist
    print("Asset not found!")
