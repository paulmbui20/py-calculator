# 🧮 Py Calculator

This is a simple command-line calculator built with Python that performs basic arithmetic operations — **addition (+)**, **subtraction (-)**, **multiplication (\*)**, and **division (/)**.

---

## ✨ Features

* Supports the four basic math operations:

    * ➕ Addition
    * ➖ Subtraction
    * ✖ Multiplication
    * ➗ Division (with zero-division error handling)
* User-friendly prompts and messages
* Handles invalid inputs gracefully
* Exit anytime by typing `exit`

---

## 📂 Project Structure

```
calculator.py   # Main Python script containing the calculator logic
README.md       # Project documentation (this file)
```

---

## 🚀 Getting Started

### 1. Prerequisites

Make sure you have **Python 3.x** installed.
Check your version by running:

```bash
python --version
```

or

```bash
python3 --version
```

---

### 2. Running the Calculator

Clone/download this repository, navigate to the project folder, and run:

```bash
python calculator.py
```

or (depending on your setup):

```bash
python3 calculator.py
```

---

## 🎮 Usage Example

Once you run the program, you’ll see:

```
Welcome to the Py Calculator 🧮
This calculator perform addition (+), subtraction (-), multiplication (*), and division (/) on any numbers.
Type 'exit' anytime to quit.
```

Example interaction:

```
Enter the first number: 10
Enter the second number: 5
Enter the operation (+, -, *, /): *
✅ 10.0 * 5.0 = 50.0
```

Division by zero is safely handled:

```
Enter the first number: 8
Enter the second number: 0
Enter the operation (+, -, *, /): /
❌ Error: Division by zero is not allowed.
```

Type `exit` anytime to quit:

```
Enter the first number: exit
👋 Thanks for using the Py calculator! Goodbye.
```

---

## ⚠ Error Handling

* Invalid numbers:

  ```
  Enter the first number: abc
  ⚠ Invalid input! Please enter a valid number.
  ```
* Invalid operation:

  ```
  Enter the operation (+, -, *, /): ^
  ⚠ Invalid operation. Please use +, -, *, or /.
  ```

---

## 🛠 Future Improvements

* Add support for more advanced operations (square roots, exponents, percentages, etc.)
* Allow multiple chained calculations
* Add a graphical user interface (GUI)
* Provide memory storage for previous results

---

## 📜 License

This project is open-source and available under the **MIT License**.
