import get_same_q_and_r_sum as get_same_q_and_r_sum

def test_get_same_q_and_r_sum():
    assert get_same_q_and_r_sum.get_same_q_and_r_sum(1) == 0
    assert get_same_q_and_r_sum.get_same_q_and_r_sum(2) == 3
    assert get_same_q_and_r_sum.get_same_q_and_r_sum(3) == 12
    assert get_same_q_and_r_sum.get_same_q_and_r_sum(4) == 30
    assert get_same_q_and_r_sum.get_same_q_and_r_sum(5) == 60