import operator

from sage.all import exp, log, solve


def is_equality(expr) -> bool:
    """Returns whether the expression is an equality or not.

    Args:
        expr : The expression to check.
    """

    return hasattr(expr, "operator") and expr.operator() == operator.eq


def expr_depth(expr) -> int:

    op = getattr(expr, "operator", lambda: None)()

    if op is None:
        return 0

    ops = expr.operands()

    if not ops:
        return 0

    return 1 + max(expr_depth(sub) for sub in ops)


# Tries the depth euristic
def get_simplified_constant(expr):
    depth = expr_depth(expr)

    try:
        log_expr = log(expr).expand_log().simplify_full()

        if expr_depth(log_expr) < depth:
            return log_expr
    except:
        pass

    try:
        exp_expr = exp(expr).simplify_full()

        if expr_depth(exp_expr) < depth:
            return exp_expr
    except:
        pass

    return expr


def replace_expression(expr, a, b):
    for v in a.variables():
        sres = solve(a == b, v)
        if len(sres) == 1:
            return expr.subs(v == sres[0].right()).simplify_full()

    return expr
