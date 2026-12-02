# Campus Asset and Laboratory Inventory System

## 1. Introduction

The Campus Asset and Laboratory Inventory System is a Python-based application developed to manage laboratory equipment and other college assets.

The application helps maintain asset records digitally instead of using a traditional paper register. It allows users to add, view, search, update, and delete assets. It also provides options to issue and return assets.

## 2. Problem Statement

Managing college laboratory equipment manually can lead to problems such as missing records, duplicate asset IDs, difficulty tracking issued equipment, and errors in maintaining information.

This project provides a simple digital solution to make asset management easier and more organized.

## 3. Project Objectives

- Maintain asset records digitally.
- Prevent duplicate asset IDs.
- Track asset availability.
- Manage asset issue and return operations.
- Store information using JSON files.
- Validate user input and handle errors.

## 4. Features

- **Add Asset:** Register new laboratory equipment.
- **View Assets:** Display all registered assets.
- **Search Asset:** Find an asset using its ID.
- **Update Asset:** Modify existing asset details.
- **Delete Asset:** Delete an asset if it is not currently issued.
- **Issue Asset:** Assign an asset to a borrower.
- **Return Asset:** Update the asset status after it is returned.
- **Input Validation:** Check empty fields, duplicate IDs, and invalid dates.
- **JSON Storage:** Save and retrieve asset information.

## 5. Technologies Used

- Python 3
- JSON
- VS Code
- Object-Oriented Programming (OOP)

## 6. Project Folder Structure

```text
Campus-Asset-Inventory/
│
├── models/
│   ├── asset.py
│   └── transaction.py
│
├── storage/
│   └── json_storage.py
│
├── services/
│   ├── asset_service.py
│   └── validation.py
│
├── data/
│   └── assets.json
│
├── tests/
│
├── main.py
└── README.md
```

## 7. How to Run the Project

1. Install Python 3 on your computer.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

```bash
python main.py
```

5. The main menu will appear.
6. Select an option and follow the instructions displayed on the screen.

## 8. Data Storage

The application uses a JSON file named `assets.json` to store asset information.

Each asset contains details such as:

- Asset ID
- Asset Name
- Category
- Purchase Date
- Condition
- Status

When an asset is issued, borrower details and transaction dates are also stored.

## 9. Project Limitations

- The application runs through a command-line interface.
- It does not have a graphical user interface.
- JSON storage does not provide built-in encryption or tamper protection.
- The application is designed for a small college inventory system.

## 10. Future Improvements

- Develop a graphical user interface.
- Add user login and authentication.
- Generate inventory reports.
- Maintain a separate transaction history.
- Add database support using MySQL or SQLite.

## 11. Conclusion

The Campus Asset and Laboratory Inventory System provides a simple way to manage college laboratory equipment using Python.

This project demonstrates the use of Python functions, classes, modules, JSON file handling, input validation, and exception handling in a practical application.