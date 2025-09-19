# Kaprekar Number Checker

This Python script checks whether a given number is a **Kaprekar number**.

---

## What Is a Kaprekar Number?

A **Kaprekar number** is a special number such that when squared, the number can be split into two parts that sum back to the original number.

**Example:**
- 45² = 2025  
- Split into "20" and "25"  
- 20 + 25 = 45 → Kaprekar number  

---

## How It Works

1. Prompts you to enter a positive integer.  
2. Squares the number.  
3. Splits the squared value into two parts:  
   - **Right part** → last `d` digits (where `d` = number of digits in the original number).  
   - **Left part** → remaining digits (or 0 if none).  
4. Adds the two parts.  
5. If the sum equals the original number, it is a Kaprekar number.  
6. Prints the result accordingly.  

---

## How to Run

Save the file as `kaprekar_number_checker.py` and run it:

```bash
python kaprekar_number_checker.py
