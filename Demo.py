def atm(total_balance, withdraw_amount):
    remaining_amount = total_balance
    message = ""
    if withdraw_amount % 5 != 0:
        message = "Unsuccessful Transaction"
    elif (withdraw_amount + 0.50) > total_balance:
        message = "Insufficient Funds"
    else:
        remaining_amount = total_balance - withdraw_amount - 0.50
        message = "Successful Transaction"
    return remaining_amount, message

input_str = input()
space_index = -1
for i in range(len(input_str)):
    if input_str[i] == ' ':
        space_index = i
        break

amount_str = ""
balance_str = ""
for i in range(space_index):
    amount_str += input_str[i]
for i in range(space_index + 1, len(input_str)):
    balance_str += input_str[i]

amount = 0
for ch in amount_str:
    amount = amount * 10 + (ord(ch) - ord('0'))

dot_found = False
decimal_part = 0
decimal_multiplier = 0.1
balance = 0.0
for ch in balance_str:
    if ch == '.':
        dot_found = True
    elif not dot_found:
        balance = balance * 10 + (ord(ch) - ord('0'))
    else:
        balance += (ord(ch) - ord('0')) * decimal_multiplier
        decimal_multiplier /= 10

remaining, msg = atm(balance, amount)

rem_int = int(remaining)
rem_dec = int(round((remaining - rem_int) * 100))
result = str(rem_int) + '.'
if rem_dec < 10:
    result += '0'
result += str(rem_dec)

print(result + ' ' + ("SUCCESS" if msg == "Successful Transaction" else "NOT ENOUGH FUND"))
