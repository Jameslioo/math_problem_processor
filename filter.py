import re
from typing import List


def filter_problems(problems: List[str]) -> List[str]:
    """
    Filter math problems that start with 'Simplify' or 'Solve'.
    
    Args:
        problems (List[str]): A list of problem strings.

    Returns:
        List[str]: A filtered list containing only problems that
                   begin with 'Simplify' or 'Solve'.
    """
    pattern = re.compile(r"^(Simplify|Solve)")
    return [p for p in problems if pattern.match(p)]


if __name__ == "__main__":
    sample = [
        "Simplify: 3 + 5",
        "Derive: d/dx(x^3)",
        "Solve: x - 4 = 9",
        "Simplify: 10 - 2",
        "Graph: y = x^2"
    ]
    print(filter_problems(sample))