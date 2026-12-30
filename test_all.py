"""
test_all.py
Pytest test suite for ATM System OOP project.
Covers: Account, Bank, Customer, Card, Transactions, and ATM features.
"""

import pytest

from Account import Account
from Bank import Bank
from Customer import Customer
from Card import Card
from Transactions import WithdrawTransaction, DepositTransaction, BalanceInquiry, Transfer


# ==============================
# Fixtures
# ==============================

@pytest.fixture
def setup_bank():
    """Fixture that sets up a test bank with customer, accounts, and card."""
    bank = Bank("NBE", "#45455")
    customer = Customer("Anas", "Cairo", "0123456789", "anas@example.com")

    acc1 = Account("1111")
    acc2 = Account("2222")

    card1 = Card("card-123", "0000")
    acc1.link_card(card1)

    customer.add_account(acc1)
    customer.add_account(acc2)
    bank.add_customer(customer)

    return [bank, customer, acc1, acc2, card1]


# ==============================
# Account Tests
# ==============================

def test_account_initialization(setup_bank):
    """Test that an account is created with zero balance and no transactions."""
    acc1 = setup_bank[2]
    assert acc1.balance == 0.0
    assert acc1.transaction_history == []


def test_account_link_card(setup_bank):
    """Test linking a card to an account."""
    acc1 = setup_bank[2]
    card1 = setup_bank[4]
    assert acc1.linked_card == card1


# ==============================
# Bank Tests
# ==============================

def test_bank_add_customer(setup_bank):
    """Test that adding a customer stores their accounts in the bank."""
    bank = setup_bank[0]
    acc1 = setup_bank[2]
    acc2 = setup_bank[3]
    assert acc1.account_number in bank.accounts
    assert acc2.account_number in bank.accounts


# ==============================
# Customer Tests
# ==============================

def test_customer_details(setup_bank):
    """Test customer stores personal information correctly."""
    customer = setup_bank[1]
    assert customer.name == "Anas"
    assert customer.email == "anas@example.com"
    assert len(customer.accounts) == 2


# ==============================
# Card Tests
# ==============================

def test_card_pin_change_success(setup_bank):
    """Test changing card PIN with the correct old PIN."""
    card1 = setup_bank[4]
    assert card1.pin_setter("0000", "1234") is True
    assert card1.pin_getter == "1234"


def test_card_pin_change_fail(setup_bank):
    """Test that entering wrong old PIN fails to change the PIN."""
    card1 = setup_bank[4]
    assert card1.pin_setter("9999", "5678") is False
    assert card1.pin_getter != "5678"


# ==============================
# Transaction Tests
# ==============================

def test_deposit_transaction(setup_bank):
    """Test that a deposit increases account balance and adds a transaction."""
    acc1 = setup_bank[2]
    transaction = DepositTransaction(200)
    transaction.execute(acc1)
    assert acc1.balance == 200
    assert acc1.transaction_history[-1].transaction_type.value == "Deposit"


def test_withdraw_transaction(setup_bank):
    """Test withdrawing from an account with sufficient funds."""
    acc1 = setup_bank[2]
    acc1.balance = 300
    transaction = WithdrawTransaction(100)
    transaction.execute(acc1)
    assert acc1.balance == 200
    assert acc1.transaction_history[-1].transaction_type.value == "Withdraw"


def test_withdraw_insufficient_funds(setup_bank, capsys):
    """Test withdrawing with insufficient funds prints an error."""
    acc1 = setup_bank[2]
    transaction = WithdrawTransaction(500)
    transaction.execute(acc1)
    captured = capsys.readouterr()
    assert "Insufficient funds" in captured.out
    assert acc1.balance == 0


def test_balance_inquiry_transaction(setup_bank):
    """Test balance inquiry transaction records current balance."""
    acc1 = setup_bank[2]
    acc1.balance = 1000
    transaction = BalanceInquiry()
    transaction.execute(acc1)
    assert acc1.transaction_history[-1].transaction_type.value == "Balance Inquiry"
    assert acc1.transaction_history[-1].amount == 1000


def test_transfer_transaction_success(setup_bank):
    """Test successful transfer between two accounts."""
    bank = setup_bank[0]
    acc1 = setup_bank[2]
    acc2 = setup_bank[3]
    acc1.balance = 500
    transaction = Transfer(200, acc2.account_number)
    transaction.execute(acc1, bank)
    assert acc1.balance == 300
    assert acc2.balance == 200
    assert acc1.transaction_history[-1].transaction_type.value == "Transfer"
    assert acc2.transaction_history[-1].transaction_type.value == "Transfer"


def test_transfer_invalid_destination(setup_bank, capsys):
    """Test transferring to a non-existent account prints error."""
    bank = setup_bank[0]
    acc1 = setup_bank[2]
    acc1.balance = 500
    transaction = Transfer(100, "fake123")
    transaction.execute(acc1, bank)
    captured = capsys.readouterr()
    assert "Invalid destination account" in captured.out
    assert acc1.balance == 500


def test_transfer_insufficient_funds(setup_bank, capsys):
    """Test transfer with insufficient funds prints error."""
    bank = setup_bank[0]
    acc1 = setup_bank[2]
    acc2 = setup_bank[3]
    acc1.balance = 50
    transaction = Transfer(200, acc2.account_number)
    transaction.execute(acc1, bank)
    captured = capsys.readouterr()
    assert "Insufficient funds" in captured.out
    assert acc1.balance == 50
    assert acc2.balance == 0


def test_withdraw_all_balance(setup_bank):
    # 获取测试账户
    acc1 = setup_bank[2]

    # 设置初始余额为500
    acc1.balance = 500

    # 创建一笔500元的取款交易
    transaction = WithdrawTransaction(500)

    # 执行取款操作
    transaction.execute(acc1)

    # 验证取款后余额是否为0
    assert acc1.balance == 0

    # 验证最后一条交易记录是否为取款
    assert acc1.transaction_history[-1].transaction_type.value == "Withdraw"

@pytest.mark.parametrize("balance, amount, expected", [
    (500, 100, 400),
    (500, 499, 1),
    (500, 500, 0),
    (500, 501, 500),
    (500, 1000, 500),
])
def test_withdraw_multiple(setup_bank, balance, amount, expected):
    # 获取测试账户
    acc1 = setup_bank[2]

    # 设置初始余额
    acc1.balance = balance

    # 执行取款操作
    transaction = WithdrawTransaction(amount)
    transaction.execute(acc1)

    # 验证最终余额
    assert acc1.balance == expected

from unittest.mock import patch
from main import main


def test_login_success():
    # 模拟输入正确密码
    with patch("getpass.getpass", return_value="0000") as pin_input:

        # 模拟进入菜单后选择7退出
        with patch("builtins.input", side_effect=["7"]) as menu:
            main()

    # 验证调用了隐藏密码输入功能
    pin_input.assert_called_once()

    # 验证成功进入主菜单
    menu.assert_called_once()
    assert "Choose an option" in menu.call_args.args[0]


def test_login_failed(capsys):
    # 模拟输入错误密码
    with patch("getpass.getpass", return_value="1234"):

        # 监控程序是否进入主菜单
        with patch("builtins.input") as menu:
            main()

    # 获取屏幕输出
    captured = capsys.readouterr()

    # 验证错误提示
    assert "Invalid card or PIN." in captured.out

    # 验证没有进入主菜单
    menu.assert_not_called()