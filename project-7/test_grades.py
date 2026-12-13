from grades import letter_grade

def test_boundaries():
    assert letter_grade(90) == "A"
    assert letter_grade(89.99) == "B"
    assert letter_grade(59.99) == "F"
