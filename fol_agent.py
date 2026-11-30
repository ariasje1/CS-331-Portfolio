from typing import Any

def unify(symbols: dict, expr_1: list[Any], expr_2: list[Any], subs: list[Any]) -> bool:
    """Unify expr_1 and expr_2. Add all substitutions to the argument subs.

    Args:
      symbols: A dictionary with 4 properties containing the symbols used in expr_1 and expr_2.
      expr_1: The first expression.
      expr_2: The second expression.
      subs: A list, initially empty. If the unification is successful, your code
          must populate subs with the substitutions corresponding to an MGU for
          the 2 expressions.

    Returns:
      True if unification succeeds, False otherwise.
    """
    variables = set(symbols['variables'])

    theta: dict[str, Any] = {}

    if not _unify_terms(expr_1, expr_2, theta, variables):
        return False

    subs.extend([var, value] for var, value in theta.items())
    return True


def _unify_terms(t1: Any, t2: Any, theta: dict[str, Any], variables: set[str]) -> bool:
    """Unify two terms (or expressions), extending theta in place."""
    # Apply every substitution found so far to the parts not yet processed.
    t1 = _substitute(t1, theta)
    t2 = _substitute(t2, theta)

    if t1 == t2:
        return True
    if _is_variable(t1, variables):
        return _bind(t1, t2, theta)
    if _is_variable(t2, variables):
        return _bind(t2, t1, theta)
    if isinstance(t1, list) and isinstance(t2, list):
        # Predicates/functions must have the same symbol and the same arity.
        if t1[0] != t2[0] or len(t1) != len(t2):
            return False
        for arg_1, arg_2 in zip(t1[1:], t2[1:]):
            if not _unify_terms(arg_1, arg_2, theta, variables):
                return False
        return True

    # Two different constants, or a constant against a function.
    return False


def _bind(var: str, term: Any, theta: dict[str, Any]) -> bool:
    """Add the substitution var/term to theta, unless the occurs check fails."""
    if _occurs(var, term):
        return False

    # Compose the new substitution with the existing ones so that earlier
    # values that mention var are updated
    new_binding = {var: term}
    for bound_var in theta:
        theta[bound_var] = _substitute(theta[bound_var], new_binding)
    theta[var] = term
    return True


def _substitute(term: Any, theta: dict[str, Any]) -> Any:
    """Return a copy of term with the substitutions in theta applied."""
    if isinstance(term, list):
        # term[0] is a predicate or function symbol and is never substituted.
        return [term[0]] + [_substitute(arg, theta) for arg in term[1:]]
    return theta.get(term, term)


def _occurs(var: str, term: Any) -> bool:
    """Occurs check: True if var appears anywhere inside term."""
    if isinstance(term, list):
        return any(_occurs(var, arg) for arg in term[1:])
    return term == var


def _is_variable(term: Any, variables: set[str]) -> bool:
    return isinstance(term, str) and term in variables
