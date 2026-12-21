# 📈 Stock Portfolio Tracker

## 📌 Project Overview
The **Stock Portfolio Tracker** is a Python-based application developed as part of **Task 2 of the CodeAlpha Python Programming Internship**.

This project allows users to check their stock investment value by entering a stock symbol and the number of shares they own. It calculates the total investment and saves the portfolio details into a CSV file.

## 🎯 Features
- Supports multiple stock symbols: AAPL, TSLA, GOOGL, MSFT, and AMZN.
- Accepts stock name and quantity from the user.
- Calculates total investment automatically.
- Displays stock portfolio details.
- Saves the results into a CSV file.
- Displays an error message for unavailable stocks.

## 🛠️ Technologies Used
- **Programming Language:** Python
- **Module:** CSV
- **File Format:** CSV (Comma-Separated Values)

## 💻 How to Run the Project

1. Install Python on your system.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Run the following command:

```bash
python Stock_Portfolio_Tracker.py
```

6. Enter the stock symbol and quantity when prompted.
7. View the calculated investment details.

## 📊 Supported Stocks

| Stock Symbol | Price Per Share |
|---|---:|
| AAPL | 180 |
| TSLA | 250 |
| GOOGL | 140 |
| MSFT | 420 |
| AMZN | 180 |

*Note: These are predefined sample prices in the program, not live market prices.*

## ▶️ Sample Execution

**Input:**
```text
ENTER STOCK NAME: AAPL
ENTER QUANTITY: 5
```

**Output:**
```text
--- STOCK PORTFOLIO ----
STOCK: AAPL
PRICE PER SHARE: 180
QUANTITY: 5
TOTAL INVESTMENT: 900

Result saved to stock_portfolio_tracker.csv
```

## 📁 Output File
The program generates a CSV file named:

`stock_portfolio_tracker.csv`

It stores the following information:
- Stock Name
- Price Per Share
- Quantity
- Total Investment

## 📚 Concepts Used
- Python Dictionaries
- User Input and Output
- Conditional Statements
- Arithmetic Operations
- File Handling
- CSV Module

## 👨‍💻 Internship Details
- **Platform:** CodeAlpha
- **Internship:** Python Programming Internship
- **Task:** Task 2 – Stock Portfolio Tracker

## 🏁 Conclusion
This project demonstrates the practical implementation of Python programming concepts, including dictionaries, conditional statements, calculations, and CSV file handling. It provides a simple way to calculate and store stock investment details.

---

**Developed as part of the CodeAlpha Python Programming Internship.**
