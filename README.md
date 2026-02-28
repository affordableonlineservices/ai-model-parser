# 🤖 AI Model Response Parser

## 📝 Project Overview
This project simulates a real-world AI engineering task: handling structured data returned by a Large Language Model (LLM). In production, AI outputs are often delivered as JSON strings that require cleaning, filtering, and transformation before they can be used by an application.

This script parses a raw JSON response, identifies **active users** within a nested data structure, and extracts their contact information for reporting.

## 🚀 Key Features
* **JSON Deserialization:** Utilizes Python's `json` library to convert raw string outputs into manipulatable dictionaries.
* **Data Validation:** Implements "Defensive Programming" by using `.get()` methods to prevent script crashes if keys are missing.
* **Conditional Filtering:** Efficiently filters a list of objects based on boolean logic (`active: true`).
* **Modular Design:** Organized into reusable functions with professional entry points (`if __name__ == "__main__":`).

## 🛠️ Technologies & Tools
* **Language:** Python 3.x
* **Environment:** VS Code
* **Version Control:** Git/GitHub

## 📂 Repository Structure
```text
├── data/               # Folder for raw JSON response samples
├── .gitignore          # Prevents tracking of system/cache files
├── parser.py           # Main logic for parsing and filtering
└── README.md           # Project documentation