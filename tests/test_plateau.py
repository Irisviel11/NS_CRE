from nscre.domain.plateau import billion_soft_cap


def test_billion_soft_cap_diminishes_after_threshold():
    assert billion_soft_cap(800) == 800
    assert billion_soft_cap(2000) < 2000
    assert billion_soft_cap(2000) > 1000
