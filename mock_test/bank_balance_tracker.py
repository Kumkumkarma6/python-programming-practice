'''
Scenario: Bank Balance Tracker

Ek function bank_account(initial_balance) create karo.

Requirements:
1. Outer function mein balance variable initialize karo.
2. Inner function deposit(amount) banao.
3. Amount positive hona chahiye.
4. Valid amount balance mein add karo.
5. Updated balance return karo.
6. nonlocal use karo.
7. Inner function return karo, execute nahi.
'''
def bank_account(initial_balance):
    main_balance=50000
    def deposit(amount):
        nonlocal main_balance
        if amount<=0:
            print("insufficiant balance")
        else:
            main_balance+=amount
        return main_balance
    return deposit
Deposit=bank_account(3000)
print(Deposit(5000))
