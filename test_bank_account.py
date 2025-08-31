import unittest
from bank_account import BankAccount

class TestBankAccount(unittest.TestCase):

    # here we make sure the initliazation works
    def test_initial_balance_default(self):
        acc = BankAccount("wolverine")
        self.assertEqual(acc.get_balance(), 0)

    def test_initial_balance_custom(self):
        acc = BankAccount("storm", 100)
        self.assertEqual(acc.get_balance(), 100)

    def test_owner_name(self):
        acc = BankAccount("Charles", 50)
        self.assertEqual(acc.owner, "Charles")

    # a couple of deposit tests
    def test_deposit_positive(self):
        acc = BankAccount("Magnus", 0)
        acc.deposit(50)
        self.assertEqual(acc.get_balance(), 50)

    def test_multiple_deposits(self):
        acc = BankAccount("Rogue", 0)
        acc.deposit(20)
        acc.deposit(30)
        self.assertEqual(acc.get_balance(), 50)

    def test_deposit_large(self):
        acc = BankAccount("Beast", 1000)
        acc.deposit(1_000_000)
        self.assertEqual(acc.get_balance(), 1_001_000)

    def test_deposit_zero(self):
        acc = BankAccount("Wolverine", 100)
        with self.assertRaises(ValueError):
            acc.deposit(0)

    def test_deposit_negative(self):
        acc = BankAccount("Gambit", 100)
        with self.assertRaises(ValueError):
            acc.deposit(-50)

    #lets test withdrawing
    def test_withdraw_valid(self):
        acc = BankAccount("Beast", 200)
        acc.withdraw(50)
        self.assertEqual(acc.get_balance(), 150)

    def test_withdraw_all_balance(self):
        acc = BankAccount("Nightcrawler", 100)
        acc.withdraw(100)
        self.assertEqual(acc.get_balance(), 0)

    def test_withdraw_too_much(self):
        acc = BankAccount("Colossus", 50)
        with self.assertRaises(ValueError):
            acc.withdraw(100)

    def test_withdraw_zero(self):
        acc = BankAccount("Mystique", 100)
        with self.assertRaises(ValueError):
            acc.withdraw(0)

    def test_withdraw_negative(self):
        acc = BankAccount("Jean", 100)
        with self.assertRaises(ValueError):
            acc.withdraw(-10)

    # a few transferring tests
    def test_transfer_valid(self):
        acc1 = BankAccount("Scott", 100)
        acc2 = BankAccount("Jean", 50)
        acc1.transfer(acc2, 40)
        self.assertEqual(acc1.get_balance(), 60)
        self.assertEqual(acc2.get_balance(), 90)

    def test_transfer_all_balance(self):
        acc1 = BankAccount("Spyke", 200)
        acc2 = BankAccount("Cable", 0)
        acc1.transfer(acc2, 200)
        self.assertEqual(acc1.get_balance(), 0)
        self.assertEqual(acc2.get_balance(), 200)

    def test_transfer_insufficient_funds(self):
        acc1 = BankAccount("Bishop", 50)
        acc2 = BankAccount("Havok", 50)
        with self.assertRaises(ValueError):
            acc1.transfer(acc2, 100)

    def test_transfer_negative_amount(self):
        acc1 = BankAccount("Forge", 100)
        acc2 = BankAccount("Emma", 100)
        with self.assertRaises(ValueError):
            acc1.transfer(acc2, -10)

    def test_transfer_zero_amount(self):
        acc1 = BankAccount("Phoenix", 100)
        acc2 = BankAccount("Cyclops", 50)
        with self.assertRaises(ValueError):
            acc1.transfer(acc2, 0)

    def test_transfer_non_account(self):
        acc1 = BankAccount("Xavier", 100)
        with self.assertRaises(TypeError):
            acc1.transfer("NotAnAccount", 50)

    # testing some balance consistency
    def test_balance_consistency_after_deposit_and_withdraw(self):
        acc = BankAccount("Iceman", 100)
        acc.deposit(50)
        acc.withdraw(30)
        self.assertEqual(acc.get_balance(), 120)

    def test_multiple_operations(self):
        acc = BankAccount("Angel", 0)
        acc.deposit(100)
        acc.withdraw(40)
        acc.deposit(10)
        self.assertEqual(acc.get_balance(), 70)

    # edge cases
    def test_large_balance_operations(self):
        acc = BankAccount("Psylocke", 1_000_000)
        acc.deposit(1_000_000)
        acc.withdraw(500_000)
        self.assertEqual(acc.get_balance(), 1_500_000)

    def test_transfer_back_and_forth(self):
        acc1 = BankAccount("Magik", 100)
        acc2 = BankAccount("Quiksilver", 50)
        acc1.transfer(acc2, 50)
        acc2.transfer(acc1, 30)
        self.assertEqual(acc1.get_balance(), 80)
        self.assertEqual(acc2.get_balance(), 70)

    def test_multiple_accounts_independence(self):
        acc1 = BankAccount("Wanda", 100)
        acc2 = BankAccount("Jubilee", 200)
        acc1.deposit(50)
        acc2.withdraw(100)
        self.assertEqual(acc1.get_balance(), 150)
        self.assertEqual(acc2.get_balance(), 100)

    def test_transfer_does_not_affect_other_accounts(self):
        acc1 = BankAccount("Logan", 100)
        acc2 = BankAccount("Charles", 100)
        acc3 = BankAccount("Hank", 100)
        acc1.transfer(acc2, 50)
        self.assertEqual(acc3.get_balance(), 100)

    def test_multiple_withdrawals_until_empty(self):
        acc = BankAccount("Sabertooth", 50)
        acc.withdraw(20)
        acc.withdraw(20)
        acc.withdraw(10)
        self.assertEqual(acc.get_balance(), 0)

    def test_balance_after_failed_withdraw(self):
        acc = BankAccount("Erik", 30)
        try:
            acc.withdraw(100)
        except ValueError:
            pass
        self.assertEqual(acc.get_balance(), 30)


if __name__ == "__main__":
    unittest.main()
