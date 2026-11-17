# Ticket Price Calculator

A simple command-line Python application that calculates total ticket prices based on seat class, age group, and ticket quantity.

## Pricing Rules

### Normal Seats (\$10 base price)
* **Toddler:** Free (\$0)
* **Kid:** \$5 per ticket (\$5 discount)
* **Senior Citizen:** \$8 per ticket (\$2 discount)
* **Adult:** \$10 per ticket

### VIP Seats (\$30 base price)
* **Toddler, Kid, Adult:** \$30 per ticket
* **Senior Citizen:** 6% discount (\$28.20 per ticket)

## How to Run

1. Make sure you have Python 3 installed on your computer.
2. Clone or download this repository.
3. Open your terminal or command prompt in the project folder and run:

```bash
python ticket_calculator.py
```

## Example Usage

```text
========================
Ticket Price Calculator
========================

Information about you.

Enter your Age (Kid, Toddler, Adult, Senior citizen): senior citizen
Enter your seat standard (Normal or VIP): VIP
How many tickets do you want? 2

Okay, the process has ended!
For your information, Normal seats are \$10 and VIP seats are \$30.
---------------------------------------------------

VIP Seat
Senior Citizens get a 6% Discount!
So your Total Ticket price is \$ 56.4
```
