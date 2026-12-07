# Bank Account Simulation (Python)

A small, menu-driven **bank account simulator** written in **basic Python** for the Capstone-I project (Group 21, IIT Patna).
It runs in the console (terminal or Google Colab), saves its data in a text file and uses **fictional data only**.
It is a learning project: it is not connected to any real bank and does not handle real money.

[Open in Google Colab](https://colab.research.google.com/drive/171gfpnWthKsyT7MMJ_lMVvK5kanIRySM?usp=sharing)

## Features

- Login with account number and PIN, **3 attempts**, then the session is locked
- Menu with 6 options: Balance, Deposit, Withdraw, Mini statement, Change PIN, Logout
- Amount checks: letters, decimals, zero and negative amounts are refused with a message
- Withdrawal larger than the balance is refused ("Insufficient balance.")
- Mini statement shows the **last 5** transactions with date and time
- Change PIN: old PIN is checked first, the new PIN must be exactly 4 digits
- Data (balance, PIN, history) is saved in `bank_data.txt` and read back on the next run
- 18 automatic test cases (`test_run.py`), all passing

## Demo account (fictional)

| Item | Value |
|---|---|
| Account number | `1001` |
| PIN | `1234` |
| Starting balance | Rs. 5000 |

## How to run

```bash
python bank.py
```

Python 3 is enough, no extra library is needed. To run the tests:

```bash
python test_run.py
```

Expected last line: `Result: 18 / 18 test cases passed`

If `bank_data.txt` is missing, the program creates it with balance 5000 and PIN 1234.
Delete `bank_data.txt` to start again from the first state.




## Screenshots

### 1. Balance, Deposit and Withdraw
<img src="./screenshots/balance_deposit_withdraw.png.webp.png" width="400" alt="Balance, Deposit and Withdraw">

### 2. Change PIN
<img src="./screenshots/change_pin.png.webp.png" width="400" alt="Change PIN">

### 3. Invalid Inputs
<img src="./screenshots/invalid_inputs.png.webp.png" width="400" alt="Invalid Inputs">

### 4. Login Lock
<img src="./screenshots/login_lock.png.webp.png" width="400" alt="Login Lock">

### 5. Unit Testing - 18/18 Passed
<img src="./screenshots/tests_18_of_18.png.webp.png" width="400" alt="All 18 Tests Passed">

## Project structure

```
bank.py            the program (menu, login, functions)
test_run.py        runs bank.py with typed inputs and checks 18 test cases
requirements.txt   notes: Python 3 standard library only
screenshots/       program output used in the report
LICENSE            MIT license
```

## How it works

| Function / part | What it does |
|---|---|
| `save_data()` | writes balance, PIN and history to `bank_data.txt` |
| `load_data()` | reads the file; creates it if it does not exist |
| `get_amount(text)` | asks for an amount, returns 0 for letters, zero or negative values |
| `add_record(kind, amount)` | adds a record with date and time to the history and saves |
| login `for` loop | three attempts for account number and PIN |
| menu `while` loop | repeats the six options until Logout |

Data file format (`bank_data.txt`): line 1 = balance, line 2 = PIN, every next line = one record
`date time,type,amount,balance after`.

## Limitations

- One fixed demo account, whole-number amounts only, console interface
- The PIN is saved as plain text in the data file
- The lock after three wrong logins lasts only for one run of the program

## Future work

Several accounts, PIN hashing with `hashlib`, transfers and interest, classes, a Tkinter interface.

## Team (Group 21)

| Member | Roll No. | Role |
|---|---|---|
| Nitish Kumar | US2603CDH44 | User interface |
| Nikhil Kumar | US2603AIH32 | Core logic |
| Nikhil Kumar | US2603CDH43 | Data and login |
| Niraj Kumar | US2604AIH31 | Testing and documentation |

## License

MIT, see `LICENSE`.
