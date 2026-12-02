
# Main file of the Campus Asset Inventory System

# Import asset management functions
from services.asset_service import (
    add_asset,
    view_assets,
    search_asset,
    update_asset,
    delete_asset,
    issue_asset,
    return_asset
)

# Import validation functions
from services.validation import (
    validate_empty,
    validate_asset,
    validate_transaction
)


# Display the application menu
def display_menu():

    print("\n========================================")
    print(" CAMPUS ASSET AND LABORATORY INVENTORY")
    print("========================================")

    print("1. Add Asset")
    print("2. View All Assets")
    print("3. Search Asset")
    print("4. Update Asset")
    print("5. Delete Asset")
    print("6. Issue Asset")
    print("7. Return Asset")
    print("8. Exit")

    print("========================================")


# Main application function
def main():

    while True:

        # Display the menu
        display_menu()

        # Get the user's choice
        choice = input("Enter your choice: ").strip()

        try:

            # Add a new asset
            if choice == "1":

                print("\n--- Add New Asset ---")

                asset_id = input("Enter Asset ID: ")
                name = input("Enter Asset Name: ")
                category = input("Enter Category: ")
                purchase_date = input("Enter Purchase Date (DD-MM-YYYY): ")
                condition = input("Enter Condition: ")

                if not validate_asset(
                    asset_id, name, category, purchase_date, condition
                ):
                    print("Invalid or empty asset details!")
                    continue

                add_asset(
                    asset_id.strip(),
                    name.strip(),
                    category.strip(),
                    purchase_date.strip(),
                    condition.strip()
                )

            # View all assets
            elif choice == "2":

                print("\n--- All Registered Assets ---")
                view_assets()

            # Search for an asset
            elif choice == "3":

                asset_id = input("Enter Asset ID to search: ")

                if not validate_empty(asset_id):
                    print("Asset ID cannot be empty!")
                    continue

                search_asset(asset_id.strip())

            # Update an asset
            elif choice == "4":

                print("\n--- Update Asset ---")

                asset_id = input("Enter Asset ID: ")
                name = input("Enter New Asset Name: ")
                category = input("Enter New Category: ")
                purchase_date = input("Enter New Purchase Date (DD-MM-YYYY): ")
                condition = input("Enter New Condition: ")

                if not validate_asset(
                    asset_id, name, category, purchase_date, condition
                ):
                    print("Invalid or empty asset details!")
                    continue

                update_asset(
                    asset_id.strip(),
                    name.strip(),
                    category.strip(),
                    purchase_date.strip(),
                    condition.strip()
                )

            # Delete an asset
            elif choice == "5":

                asset_id = input("Enter Asset ID to delete: ")

                if not validate_empty(asset_id):
                    print("Asset ID cannot be empty!")
                    continue

                delete_asset(asset_id.strip())

            # Issue an asset
            elif choice == "6":

                print("\n--- Issue Asset ---")

                asset_id = input("Enter Asset ID: ")
                borrower_name = input("Enter Borrower Name: ")
                issue_date = input("Enter Issue Date (DD-MM-YYYY): ")
                expected_return_date = input("Enter Expected Return Date (DD-MM-YYYY): ")

                if not validate_empty(asset_id) or not validate_empty(borrower_name):
                    print("Asset ID and Borrower Name cannot be empty!")
                    continue

                if not validate_transaction(issue_date, expected_return_date):
                    print("Invalid transaction dates!")
                    continue

                issue_asset(
                    asset_id.strip(),
                    borrower_name.strip(),
                    issue_date.strip(),
                    expected_return_date.strip()
                )

            # Return an asset
            elif choice == "7":

                asset_id = input("Enter Asset ID to return: ")

                if not validate_empty(asset_id):
                    print("Asset ID cannot be empty!")
                    continue

                return_asset(asset_id.strip())

            # Exit the application
            elif choice == "8":

                print("\nThank you for using the Inventory Management System!")
                break

            else:

                print("Invalid choice! Please select 1 to 8.")

        except (ValueError, OSError, KeyError) as error:

            print("An error occurred:", error)


# Start the application
if __name__ == "__main__":
    main()
