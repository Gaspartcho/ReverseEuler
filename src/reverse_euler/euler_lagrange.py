"""
Euler Lagrange

Provides
"""


def EulerLagrange(expr, t, q, qd, qdd):
    r"""Returns the function

    Args:
        expr : Expression
        t : Symbol for `t`
        q : Symbol for `q`
        qd : Symbol for `\dot{q}`
    """

    elf = (
        qdd * expr.diff(qd).diff(qd)
        + qd * expr.diff(qd).diff(q)
        + expr.diff(qd).diff(t)
        - expr.diff(q)
    )

    return elf.simplify_full()
