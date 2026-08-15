# Prime Numbers in a Range

## Description

A simple command-line Python program that finds and displays all prime numbers between a starting number and an ending number.

The program checks each number in the given range and determines whether it is prime.

## Features

* Finds prime numbers within a user-defined range
* Handles numbers less than `2`
* Checks divisibility using the modulo `%` operator
* Uses nested `for` loops to test each number
* Handles invalid input using `try` and `except`
* Simple and beginner-friendly

## Concepts Used

* Functions
* Variables
* User input
* `for` loops
* Nested loops
* `if` statements
* Boolean variables
* Modulo `%` operator
* `range()`
* `try` and `except`
* `ValueError`

## How It Works

1. The user enters a starting number.
2. The user enters an ending number.
3. The program goes through every number in the range.
4. Each number is initially assumed to be prime.
5. Numbers less than `2` are marked as not prime.
6. The program checks whether the number has any divisors.
7. If a divisor is found, the number is marked as not prime.
8. Prime numbers are printed.

## Example

```text
Enter Starting Number : 1
Enter Ending Number : 20

2
3
5
7
11
13
17
19
```

## How to Run

Make sure Python is installed on your computer.

Run the program from the terminal:

```bash
python prime_numbers_in_a_range.py
```

## What I Learned

* How to find prime numbers within a range
* How to use nested `for` loops
* How the modulo `%` operator can be used to check divisibility
* How to use a Boolean variable to track whether a number is prime
* How to handle invalid user input with `try` and `except`
* How indentation affects nested loops and conditions

## Ideas for Later

* Add a menu to let the user run the program again
* Allow the user to choose whether to display the results on one line or multiple lines
* Improve the prime-checking algorithm for better performance
* Add an option to count how many prime numbers were found

## Author

**Zunaira Shahbaz**

Aspiring Data Scientist | Python Learner
