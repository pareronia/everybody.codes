#! /usr/bin/env python3
#
# everybody.codes 2026 Quest 2
#

import itertools
import sys
from functools import cmp_to_key

from ec.common import InputData
from ec.common import SolutionBase
from ec.common import ec_samples

Output1 = int
Output2 = int
Output3 = int

TEST1 = """\
4<3 2<5 3>1 1>2 1<5 4<1 3>2 4<2 3>5 4<5
4>1 2>1 3>2 1<5 4>5 2<5 3>1 4>3 2<4 5<3
5>1 5>2 4>1 2<4 3>2 3<4 1>2 3>5 1<3 4>5
"""
TEST2 = """\
2<5 3>1 1>2 1<5 4<1 3>2 4<2 3>5 4<5
2>1 3>2 1<5 4>5 2<5 3>1 4>3 2<4 5<3
5>1 5>2 4>1 3>2 3<4 1>2 3>5 1<3 4>5
"""
TEST3 = """\
3>1 1>2 1<5 4<2 3>5
2>1 2<5 3>1 4>3 2<4 5<3
5>1 3<4 1>2 3>5
"""


class Solution(SolutionBase[Output1, Output2, Output3]):
    def part_1(self, input_data: InputData) -> Output1:
        return self.solve(input_data)

    def part_2(self, input_data: InputData) -> Output2:
        return self.solve(input_data)

    def part_3(self, input_data: InputData) -> Output3:
        return self.solve(input_data)

    def solve(self, input_data: InputData) -> int:
        def solve_line(line: str) -> int:
            def cmp(a: str, b: str) -> int:
                if (a, b) in lt:
                    return -1
                if (a, b) in gt:
                    return 1
                raise ValueError

            lst = set[str]()
            lt, gt = set[tuple[str, str]](), set[tuple[str, str]]()
            for s in line.split():
                a, op, b = s[0], s[1], s[2]
                lst |= {a, b}
                if op == "<":
                    lt.add((a, b))
                    gt.add((b, a))
                else:
                    gt.add((a, b))
                    lt.add((b, a))
            for t, a, b, c in itertools.product(lst, lst, lst, (lt, gt)):
                if (a, t) in c and (t, b) in c:
                    c.add((a, b))
            return int("".join(sorted(lst, key=cmp_to_key(cmp), reverse=True)))

        return sum(solve_line(line) for line in input_data)

    @ec_samples(
        (
            ("part_1", TEST1, 122157),
            ("part_2", TEST2, 122157),
            ("part_3", TEST3, 122157),
        )
    )
    def samples(self) -> None:
        pass


solution = Solution(2026, 2)


def main() -> None:
    solution.run(sys.argv)


if __name__ == "__main__":
    main()
