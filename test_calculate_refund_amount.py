from app.rules import HELPERS


def _f():
    assert 'calculate_refund_amount' in HELPERS, 'helper calculate_refund_amount is not registered'
    return HELPERS['calculate_refund_amount']['fn']


def test_calculate_refund_amount_example_0():
    assert _f()(**{'requested_amount_cents': 1000}) == 1000

def test_calculate_refund_amount_example_1():
    assert _f()(**{'requested_amount_cents': 500}) == 500

def test_calculate_refund_amount_example_2():
    assert _f()(**{'requested_amount_cents': 0}) == 0


# --- examiner's edge cases ---
def test_refund_zero():
    assert _f()(requested_amount_cents=0) == 0


def test_refund_one_cent():
    assert _f()(requested_amount_cents=1) == 1


def test_refund_typical_amount():
    assert _f()(requested_amount_cents=500) == 500
    assert _f()(requested_amount_cents=1000) == 1000


def test_refund_large_amount():
    # near 64‑bit signed integer max
    large = 2**63 - 1
    assert _f()(requested_amount_cents=large) == large


def test_refund_negative_amount():
    # The contract specifies “exact refund amount requested”; negative values are returned unchanged
    assert _f()(requested_amount_cents=-1) == -1
    assert _f()(requested_amount_cents=-999) == -999
