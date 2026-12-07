# Runs bank.py 5 times with typed inputs and checks 18 test cases
import subprocess, os, sys
def run(inputs, fresh=False):
    if fresh and os.path.exists("bank_data.txt"):
        os.remove("bank_data.txt")
    r = subprocess.run([sys.executable, "bank.py"], input=inputs.replace("|", "\n") + "\n",
                       capture_output=True, text=True)
    return r.stdout
res = []
def check(no, name, ok):
    res.append(ok)
    print("Test %2d  %-50s %s" % (no, name, "PASS" if ok else "FAIL"))
L = "1001|1234|"
a = run(L + "1|2|1500|3|700|3|9000|2|abc|2|-50|4|9|6", True)
b = run(L + "1|4|5|1234|5678|6")
c = run("1001|1234|1001|5678|4|6")
d = run("1001|0000|1002|1234|1001|1111", True)
f = open("bank_data.txt").read().split("\n")
e = run(L + "4|5|0000|5|1234|12ab|5|1234|99|1|6", True)
g = open("bank_data.txt").read().split("\n")
check(1,  "Valid login (1001, 1234)", "Login successful. Welcome!" in a)
check(2,  "Wrong PIN / account shows attempts left", "Wrong account number or PIN. 2 attempt(s) left." in c)
check(3,  "Three wrong logins lock the session", "Account locked for this session." in d)
check(4,  "Balance inquiry on first run", "Balance: Rs. 5000" in a)
check(5,  "Deposit of 1500", "Deposited. New balance: Rs. 6500" in a)
check(6,  "Withdrawal of 700", "Withdrawn. New balance: Rs. 5800" in a)
check(7,  "Withdrawal of 9000 (more than balance)", "Insufficient balance." in a)
check(8,  "Deposit typed as letters (abc)", "Please type numbers only." in a)
check(9,  "Deposit of negative amount (-50)", "Amount must be more than 0." in a)
check(10, "Invalid menu choice (9)", "Invalid choice. Please select 1 to 6." in a)
check(11, "Mini statement after two transactions", "Deposit" in a.split("Mini statement")[1] and "Withdraw" in a.split("Mini statement")[1])
check(12, "Mini statement with no transactions", "No transactions yet." in e)
check(13, "Logout", "Logged out. Data saved. Thank you!" in a)
check(14, "Run again: balance 5800 and old records", "Balance: Rs. 5800" in b and "Deposit" in b)
check(15, "Data file created when missing", f[0] == "5000" and f[1] == "1234")
check(16, "PIN change; new PIN works", "PIN changed successfully." in b and "Login successful" in c)
check(17, "PIN change with wrong old PIN", "Wrong old PIN." in e)
check(18, "New PIN 12ab / 99 rejected, PIN unchanged", e.count("PIN must be exactly 4 digits.") == 2 and g[1] == "1234")
print("\nResult: %d / %d test cases passed" % (sum(res), len(res)))
