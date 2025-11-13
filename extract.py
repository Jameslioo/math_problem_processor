import re
from typing import List


def extract_numbers(expression: str) -> List[int]:
    """
    Extract all integer numbers from a math expression string.

    Args:
        expression (str): A string containing a math expression.

    Returns:
        List[int]: A list of extracted integers appearing in order.
    """
    return list(map(int, re.findall(r"\d+", expression)))


if __name__ == "__main__":
    text = "Solve the equation: 4x - 7 = 21 + 3"
    print(extract_numbers(text))