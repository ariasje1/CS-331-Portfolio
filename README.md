# First-Order Logic Unification

A Python implementation of the unification algorithm for first-order logic (FOL). Given two atomic sentences, it determines whether they can be made identical and, if so, returns their **most general unifier (MGU)**: the smallest set of variable substitutions that makes both sentences equal.

Unification is the core operation behind first-order inference. It powers generalized Modus Ponens, forward and backward chaining, and resolution theorem proving.

## Features

- Unifies atomic sentences containing nested function terms of any depth
- Performs the **occurs check**, rejecting bindings that would create infinite terms such as `x/S(x)`
- Returns a fully resolved MGU, with every substitution applied to the others
- Pure Python, no dependencies outside the standard library
- Unit tests covering successful unification, failure cases and the occurs check

## How It Works

The algorithm walks both expressions in parallel and compares them term by term:

1. Substitutions found so far are applied to the current terms before they are compared.
2. Identical terms unify without a new substitution.
3. A variable unifies with any term that does not contain it, producing a new substitution. That substitution is also applied to all earlier ones, so the result stays fully resolved.
4. Two compound terms unify if they have the same predicate or function symbol, the same number of arguments, and every pair of arguments unifies.
5. Anything else fails, such as two different constants, or a constant compared with a function.

## Representation

Expressions are nested Python lists, with the symbol first and its arguments after it:

| FOL | Python |
|---|---|
| Constant or variable | `'John'`, `'x'` |
| Function | `['Mother', 'x']` |
| Atomic sentence | `['Knows', 'John', ['Mother', 'x']]` |
| Substitution `x/John` | `['x', 'John']` |
| MGU `{x/John, y/Mother(John)}` | `[['x', 'John'], ['y', ['Mother', 'John']]]` |

Symbol names follow no naming convention, so the caller declares the role of each symbol in a `symbols` dictionary (see the example below).

## Usage

```python
from fol_agent import unify

symbols = {
    'predicates': ['Knows'],
    'functions': ['Mother'],
    'variables': ['x', 'y'],
    'constants': ['John'],
}

# Knows(John, x)  and  Knows(y, Mother(y))
expr_1 = ['Knows', 'John', 'x']
expr_2 = ['Knows', 'y', ['Mother', 'y']]

subs = []
if unify(symbols, expr_1, expr_2, subs):
    print(subs)  # [['y', 'John'], ['x', ['Mother', 'John']]]
else:
    print('Expressions do not unify')
```

`unify()` returns `True` and fills `subs` with the MGU when the expressions unify. It returns `False` when they cannot be unified. The order of substitutions in `subs` is not significant.

## Examples

| Expression 1 | Expression 2 | Result |
|---|---|---|
| `Knows(John, x)` | `Knows(John, Jane)` | `{x/Jane}` |
| `Knows(John, x)` | `Knows(y, Mother(y))` | `{x/Mother(John), y/John}` |
| `Parent(x, Father(x), Mother(Bill))` | `Parent(Bill, Father(Bill), y)` | `{x/Bill, y/Mother(Bill)}` |
| `Sells(x, Bike(x))` | `Sells(Father(y), z)` | `{x/Father(y), z/Bike(Father(y))}` |
| `Knows(John, Bill)` | `Knows(John, Mary)` | Fails: different constants |
| `LessThan(x, S(x))` | `LessThan(y, y)` | Fails: occurs check |

## Running the Tests

Requires Python 3.9 or later.

```bash
python -m unittest -v fol_agent_tests
```

On Windows, use `py` instead of `python` if `python` is not on your PATH.

## Project Structure

```
.
├── fol_agent.py         # unify() and its helper functions
├── fol_agent_tests.py   # unit tests
└── README.md
```

## Reference

Russell, S., & Norvig, P. *Artificial Intelligence: A Modern Approach*, Chapter 9: Inference in First-Order Logic.
