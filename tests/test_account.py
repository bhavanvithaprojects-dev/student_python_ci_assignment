import pytest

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


def test_empty_owner():
    with pytest.raises(ValueError):
        BankAccount("")


def test_negative_opening_balance():
    with pytest.raises(ValueError):
        BankAccount("Alice", -100)


def test_invalid_deposit():
    account = BankAccount("Alice", 100)

    with pytest.raises(ValueError):
        account.deposit(0)


def test_insufficient_funds():
    account = BankAccount("Alice", 100)

    with pytest.raises(ValueError):
        account.withdraw(150)


def test_invalid_transfer():
    account = BankAccount("Alice", 100)

    with pytest.raises(TypeError):
        account.transfer_to("Bob", 20)


def test_negative_interest():
    account = BankAccount("Alice", 1000)

    with pytest.raises(ValueError):
        account.monthly_interest(-0.05)


def test_statement():
    account = BankAccount("Alice", 100)

    assert "Owner: Alice" in account.statement()
    assert "Balance: 100.00" in account.statement()
    assert "No transactions." in account.statement()


def test_statement_with_transaction():
    account = BankAccount("Alice", 100)
    account.deposit(50)

    assert "Balance: 150.00" in account.statement()
    assert "Transactions: 1" in account.statement()
