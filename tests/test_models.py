import unittest
import numpy as np
import numpy as np
from valuation import *

def test_wacc():
    np.testing.assert_allclose(wacc(80, 20, 0.1, 0.05, 0.25), 0.0875, rtol=1e-06, atol=1e-12)

def test_fcff():
    np.testing.assert_allclose(fcff(100, 0.2, 0.25, 3, 5, 2), 11, rtol=1e-06, atol=1e-12)

def test_perpetuity():
    np.testing.assert_allclose(dcf([10], 0.1, 0)['enterprise_value'], 100, rtol=1e-06, atol=1e-12)

def test_net_debt_bridge():
    v = dcf([10, 11], 0.1, 0.02, 20, 5)
    assert v['per_share'] == (v['enterprise_value'] - 20) / 5

def test_sensitivity():
    s = sensitivity([10, 11], [0.08, 0.1], [0.01, 0.03])
    assert s[0][0] > s[1][0] and s[0][1] > s[0][0]

def test_reverse():
    p = dcf([10, 12], 0.1, 0.025, 5, 2)['per_share']
    np.testing.assert_allclose(implied_terminal_growth(p, [10, 12], 0.1, 5, 2), 0.025, rtol=1e-06, atol=1e-12)

def test_invalid():
    with unittest.TestCase().assertRaises(ValueError):
        dcf([10], 0.04, 0.04)

def test_forecast():
    f = forecast(100, [0.1, 0.1], 0.2, 0.25, 0.03, 0.05, 0.1)
    assert np.allclose(f['revenue'], [110, 121])
    np.testing.assert_allclose(f['fcff'][0], 13.3, rtol=1e-06, atol=1e-12)

def load_tests(loader, tests, pattern):
    return unittest.TestSuite(unittest.FunctionTestCase(f) for n, f in sorted(globals().items()) if n.startswith("test_") and callable(f))
