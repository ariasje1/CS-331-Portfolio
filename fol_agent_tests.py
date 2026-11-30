import fol_agent
from typing import Any
import unittest

class TestUnification(unittest.TestCase):

    def check_success(self, symbols: dict, expr_1: list[Any], expr_2: list[Any], acceptable_values: list[list[Any]]):
        """Helper method to test unify() for expressions that unify.

        The function calls unify() and asserts that
            a) The unification succeeds, i.e, unify() returns True
            b) The substitutions added to "mgu" by unify() match one
                of the values in acceptable_values
        """
        mgu = []
        ret_val = fol_agent.unify(symbols, expr_1, expr_2, mgu)
        self.assertEqual(ret_val, True)
        # Sort the substitutions by the first element in each binding
        sorted_subs = sorted(mgu, key=lambda x: x[0])
        self.assertIn(sorted_subs, acceptable_values)

    def test_1(self):
        """unify(Knows(John,x), Knows(John, Jane))

        ret_val: True
        mgu: {x/Jane}
        """
        symbols = {
            'predicates': ['Knows'],
            'functions': [],
            'variables': ['x'],
            'constants': ['John', 'Jane']
        }
        expr_1 = ['Knows', 'John', 'x']
        expr_2 = ['Knows', 'John', 'Jane']
        mgu = [['x', 'Jane']]
        self.check_success(symbols, expr_1, expr_2, [mgu])

    def test_2(self):
        """unify(Knows(John,x), Knows(y, Bill))

        ret_val: True
        mgu: {x/Bill, y/John}
        """
        symbols = {
            'predicates': ['Knows'],
            'functions': [], 
            'variables': ['x', 'y'], 
            'constants': ['John', 'Bill']
        }
        expr_1 = ['Knows', 'John', 'x']
        expr_2 = ['Knows', 'y', 'Bill']
        mgu = [['x', 'Bill'], ['y', 'John']]
        self.check_success(symbols, expr_1, expr_2, [mgu])

    def test_3(self):
        """unify(Knows(John,x), Knows(y, Mother(y)))

        ret_val: True
        mgu: {x/Mother(John), y/John}
        """
        symbols = {
            'predicates': ['Knows'],
            'functions': ['Mother'],
            'variables': ['x', 'y'],
            'constants': ['John']
        }
        expr_1 = ['Knows', 'John', 'x']
        expr_2 = ['Knows', 'y', ['Mother', 'John']]
        mgu = [['x', ['Mother', 'John']], ['y', 'John']]
        self.check_success(symbols, expr_1, expr_2, [mgu])

    def test_4(self):
        """unify(Knows(John,Bill), Knows(John, Bill))

        ret_val: True
        mgu: {}
        """
        symbols = {
            'predicates': ['Knows'],
            'functions': [],
            'variables': [],
            'constants': ['John', 'Bill']
        }
        expr_1 = ['Knows', 'John', 'Bill']
        expr_2 = ['Knows', 'John', 'Bill']
        mgu = []
        self.check_success(symbols, expr_1, expr_2, [mgu])

    def test_5(self):
        """unify(Knows(John,Bill), Knows(John, Mary))

        ret_val: False
        mgu: N/A
        """
        symbols = {
            'predicates': ['Knows'],
            'functions': [],
            'variables': [],
            'constants': ['John', 'Bill', 'Mary']
        }
        expr_1 = ['Knows', 'John', 'Bill']
        expr_2 = ['Knows', 'John', 'Mary']
        ret_val = fol_agent.unify(symbols, expr_1, expr_2, [])
        self.assertEqual(ret_val, False)

    def test_6(self):
        """unify(Parent(x, Father(x), Mother(Bill)), Parent(Bill, Father(Bill), y))

        ret_val: True
        mgu: {x/Bill, y/Mother(Bill)}
        """
        symbols = {
            'predicates': ['Parent'],
            'functions': ['Mother', 'Father'],
            'variables': ['x', 'y'],
            'constants': ['Bill']
        }
        expr_1 = ['Parent', 'x', ['Father', 'x'], ['Mother', 'Bill']]
        expr_2 = ['Parent', 'Bill', ['Father', 'Bill'], 'y']
        mgu = [['x', 'Bill'], ['y', ['Mother', 'Bill']]]
        self.check_success(symbols, expr_1, expr_2, [mgu])

    def test_7(self):
        """unify(Sells(x, y, z), Sells(u, Bike(u), w))

        ret_val: True
        mgu: {u/x, w/z, y/Bike(x) } or {x/u, y/Bike(u), z/w}
        Note: There are 2 acceptable values for the MGU for this test.
            Your unify function can return either of these values.
        """
        symbols = {
            'predicates': ['Sells'],
            'functions': ['Bike'],
            'variables': ['u', 'w', 'x', 'y', 'z'],
            'constants': []
        }
        expr_1 = ['Sells', 'x', 'y', 'z']
        expr_2 = ['Sells', 'u', ['Bike', 'u'], 'w']
        acceptable_values = [[['u', 'x'], ['w', 'z'], ['y', ['Bike', 'x']]],
                            [['x', 'u'], ['y', ['Bike', 'u']], ['z', 'w']]]
        self.check_success(symbols, expr_1, expr_2, acceptable_values)

    def test_8(self):
        """unify(LessThan(x, S(x)), LessThan(y, y))

        ret_val: False
        mgu: N/A
        """
        symbols = {
            'predicates': ['LessThan'],
            'functions': ['S'],
            'variables': ['x', 'y'],
            'constants': []
        }
        expr_1 = ['LessThan', 'x', ['S', 'x']]
        expr_2 = ['LessThan', 'y', 'y']
        subs = []
        ret_val = fol_agent.unify(symbols, expr_1, expr_2, subs)
        self.assertEqual(ret_val, False)

    def test_9(self):
        """unify(Sells(John, x, S(x, T(w)), Bill), Sells(John, F(u), S(u, T(v)), Bill))

        ret_val: False
        mgu: N/A
        """
        symbols = {
            'predicates': ['Sells'],
            'functions': ['S', 'T', 'F'],
            'variables': ['x', 'u', 'v', 'w'],
            'constants': ['John', 'Bill']
        }
        expr_1 = ['Sells', 'John', 'x', ['S', 'x', ['T', 'w']], 'Bill']
        expr_2 = ['Sells', 'John', ['F', 'u'], ['S', 'u', ['T', 'v']], 'Bill']
        subs = []
        ret_val = fol_agent.unify(symbols, expr_1, expr_2, subs)
        self.assertEqual(ret_val, False)

    def test_10(self):
        """unify(Sells(x, Bike(x)), Sells(Father(y), z))

        ret_val: True
        mgu: {x/Father(y), z/Bike(Father(y))}
        """
        symbols = {
            'predicates': ['Sells'],
            'functions': ['Father', 'Bike'],
            'variables': ['x', 'y', 'z'],
            'constants': []
        }
        expr_1 = ['Sells', 'x', ['Bike', 'x']]
        expr_2 = ['Sells', ['Father', 'y'], 'z']
        mgu = [['x', ['Father', 'y']], ['z', ['Bike', ['Father', 'y']]]]
        self.check_success(symbols, expr_1, expr_2, [mgu])

    def test_11(self):
        """unify(Knows(Father(x)), Knows(Father(Sophia)))

        ret_val: True
        mgu: {x/Sophia}
        """
        symbols = {
            'predicates': ['Knows'],
            'functions': ['Father'],
            'variables': ['x'],
            'constants': ['Sophia']
        }
        expr_1 = ['Knows', ['Father', 'Sophia']]
        expr_2 = ['Knows', ['Father', 'x']]
        mgu = [['x', 'Sophia']]
        self.check_success(symbols, expr_1, expr_2, [mgu])

    def test_12(self):
        """unify(Knows(Father(x), Olivia), Knows(Father(Sophia), Olivia))

        ret_val: True
        mgu: {x/Sophia}
        """
        symbols = {
            'predicates': ['Knows'],
            'functions': ['Father'],
            'variables': ['x'],
            'constants': ['Olivia', 'Sophia']
        }
        expr_1 = ['Knows', ['Father', 'Sophia'], 'Olivia']
        expr_2 = ['Knows', ['Father', 'x'], 'Olivia']
        mgu = [['x', 'Sophia']]
        self.check_success(symbols, expr_1, expr_2, [mgu])

    def test_13(self):
        """unify(Knows(Father(x), x) vs Knows(Father(Sophia), Sophia))

        ret_val: True
        mgu: {x/Sophia}
        """
        symbols = {
            'predicates': ['Knows'],
            'functions': ['Father'],
            'variables': ['x'],
            'constants': ['Sophia']
        }
        expr_1 = ['Knows', ['Father', 'x'], 'x']
        expr_2 = ['Knows', ['Father', 'Sophia'], 'Sophia']
        mgu = [['x', 'Sophia']]
        self.check_success(symbols, expr_1, expr_2, [mgu])      

if __name__ == '__main__':
    unittest.main()
