class LowBalanceError(Exception):
    pass


# How to use it:
balance = 500
withdraw = 1000
try:
    if withdraw > balance:
        raise LowBalanceError("Not enough balance!")
except LowBalanceError as e:
    print("Error:", e)