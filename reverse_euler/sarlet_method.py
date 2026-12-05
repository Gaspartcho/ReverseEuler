from sage.all import desolve, function, integrate, var

from .utils import *


class SarletMethod_1D:
    def __init__(self, t, q, qd, Lambda, xi=None, tau=None):
        self.t = t
        self.q = q
        self.qd = qd

        self.Lambda = Lambda

        if xi is None or tau is None:
            L_vars = set(Lambda.variables())

            # Check if time translation symmetry applies
            if L_vars.issubset(set([q, qd])):
                xi = 0
                tau = 1
            else:
                raise Exception(
                    "Failed to find trivial symmetry of the Lambda. Please input manualy the symmetries."
                )

        self.xi = xi
        self.tau = tau

        self.mu = (xi - qd * tau).simplify_full()
        self.nu = self.Gamma(self.mu).simplify_full()

    def Gamma(self, f):
        return f.diff(self.t) + self.qd * f.diff(self.q) + self.Lambda * f.diff(self.qd)

    def Y(self, f):
        return self.mu * f.diff(self.q) + self.nu * f.diff(self.qd)

    def get_sigma(self):
        _C = var("_C")
        qd_f = function("qd_f")(self.q)

        sigma_de = (
            (qd_f.diff(self.q) - (self.nu / self.mu))
            .simplify_full()
            .subs({self.qd: qd_f})
        )

        de_res = desolve(sigma_de, qd_f, ivar=self.q).simplify_full()

        if not is_equality(de_res):
            de_res = qd_f == de_res

        sigma = solve(de_res, _C)[0].right().simplify_full().subs({qd_f: self.qd})

        return get_simplified_constant(sigma)

    def get_F(self):
        _C = var("_C")
        sigma_f = function("sigma_f")(self.t)
        sigma = self.get_sigma()

        F_de = (sigma_f.diff(self.t) - self.Gamma(sigma)).simplify_full()

        F_de = replace_expression(F_de, sigma, sigma_f)

        de_res = desolve(F_de, sigma_f, ivar=self.t).simplify_full()

        if not is_equality(de_res):
            de_res = sigma_f == de_res

        F = solve(de_res, _C)[0].right().simplify_full().subs({sigma_f: sigma})

        return get_simplified_constant(F)

    def get_L(self):
        F = self.get_F()

        f = (-F.diff(self.qd) / self.mu).simplify_full()

        L = integrate(integrate(f, self.qd), self.qd).simplify_full()

        l_rem = self.Gamma(L.diff(self.qd)) - L.diff(self.q).simplify_full()

        b = integrate(l_rem, self.q).simplify_full()

        L_prime = L + b

        return L_prime.simplify_full()
