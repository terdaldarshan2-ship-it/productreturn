from return_product import check_return


def test_within_seven_days():
    assert check_return(5) == "Eligible"


def test_exactly_seven_days():
    assert check_return(7) == "Eligible"


def test_after_seven_days():
    assert check_return(10) == "Not Eligible"


def test_negative_days():
    assert check_return(-1) == "Not Eligible"