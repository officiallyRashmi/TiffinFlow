from datetime import time
from main import determine_order_status

def test_order_before_cutoff():
    assert determine_order_status(time(9, 59)) == "Accepted"

def test_order_at_cutoff():
    assert determine_order_status(time(10, 0)) == "Accepted"

def test_order_after_cutoff():
    assert determine_order_status(time(10, 1)) == "Rejected"