#! /usr/bin/env python3
#
# everybody.codes 2026 Quest 1
#

import sys
from math import ceil
from math import sqrt

from ec.common import InputData
from ec.common import SolutionBase
from ec.common import ec_samples

Output1 = int
Output2 = int
Output3 = int

TEST = """3,11,12,16,24,25"""


class Solution(SolutionBase[Output1, Output2, Output3]):
    def part_1(self, input_data: InputData) -> Output1:
        ans = 0
        for x in map(int, input_data[0].split(",")):
            tmp = ceil(sqrt(x))
            ans += tmp * tmp - x
        return ans

    def part_2(self, input_data: InputData) -> Output2:
        ans = 0
        for x in map(int, input_data[0].split(",")):
            y = 3
            while True:
                tmp = 2 * y + 2 * (y - 2)
                if x <= tmp:
                    ans += tmp - x
                    break
                y += 1
        return ans

    def part_3(self, input_data: InputData) -> Output3:
        ans = 0
        for x in map(int, input_data[0].split(",")):
            y = 3
            while True:
                tmp = y * y - 1
                if x <= tmp:
                    ans += tmp - x
                    break
                y += 2
        return ans

    @ec_samples(
        (
            ("part_1", TEST, 11),
            ("part_2", TEST, 9),
            ("part_3", TEST, 61),
        )
    )
    def samples(self) -> None:
        pass


solution = Solution(2026, 1)


def main() -> None:
    solution.run(sys.argv)


if __name__ == "__main__":
    main()
