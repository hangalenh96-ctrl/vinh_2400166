import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from songuyento import la_so_nguyen_to


def test_la_so_nguyen_to():
    assert la_so_nguyen_to(17) is True
    assert la_so_nguyen_to(2) is True
    assert la_so_nguyen_to(18) is False
    assert la_so_nguyen_to(1) is False
    assert la_so_nguyen_to(-7) is False
    assert la_so_nguyen_to(97) is True


if __name__ == "__main__":
    test_la_so_nguyen_to()
    print("All tests passed!")
