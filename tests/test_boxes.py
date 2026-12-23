import pytest
from boxes import to_normalized


def test_simple_example():
    result = to_normalized([20, 10, 60, 50], width=200, height=100)
    assert result == pytest.approx([0.2, 0.3, 0.2, 0.4])


def test_b01():
    # the values inside are the ones that i have manually calculated on pen and paper and checked them with llm as a judge.
    my_answer = [0.5, 0.5, 0.5, 0.5]
    result = to_normalized([160, 120, 480, 360], width=640, height=480)
    assert result == pytest.approx(my_answer)