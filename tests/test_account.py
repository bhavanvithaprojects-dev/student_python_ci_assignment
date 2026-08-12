from student_account.account import BankAccount


def test_deposit_increases_balance():
    account = BankAccount("Alice", 100)
    assert account.deposit(50) == 150


def test_withdraw_decreases_balance():
    account = BankAccount("Alice", 100)
    assert account.withdraw(30) == 70


def test_initial_balance():
    account = BankAccount("Alice", 100)
    assert account.balance == 100


def test_default_balance():
    account = BankAccount("Bob")
    assert account.balance == 0


def test_transaction_count():
    account = BankAccount("Alice", 100)
    account.deposit(50)
    assert account.transaction_count == 1


def test_transfer():
    account1 = BankAccount("Alice", 100)
    account2 = BankAccount("Bob", 50)

    account1.transfer_to(account2, 20)

    assert account1.balance == 80
    assert account2.balance == 70


def test_interest():
    account = BankAccount("Alice", 1000)

    interest = account.monthly_interest(0.12)

    assert interest == 10
    assert account.balance == 1010
