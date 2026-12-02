from src.services.BaseSolution import BaseSolution, timer, SOLUTIONS


# https://adventofcode.com/2026/day/2
WAYPOINT_PATTERN = "roygbv"


class Solution(BaseSolution):
    def __init__(self):
        super().__init__()
        self.answer_test = 0
        self.answer_one = 0
        self.answer_two = 0
        self.data = None

    def setup(self):
        if self.current_solution == SOLUTIONS.TEST:
            self.data = self.input_test_data
        elif self.current_solution == SOLUTIONS.ONE:
            self.data = self.input_data
        elif self.current_solution == SOLUTIONS.TWO:
            self.data = self.input_data

    def find_next(self, pattern: str, current_index: int) -> int:
        target_index = WAYPOINT_PATTERN.index(pattern)
        distance = (target_index - current_index) % len(WAYPOINT_PATTERN)
        return distance or len(WAYPOINT_PATTERN)

    def rearranged_distance(self, program: str) -> int:
        remaining = {}
        for pattern in program.strip():
            remaining[pattern] = remaining.get(pattern, 0) + 1

        current_index = 0
        total_distance = 0

        while remaining:
            pattern = max(
                remaining,
                key=lambda candidate: self.find_next(candidate, current_index),
            )
            distance = self.find_next(pattern, current_index)
            total_distance += distance
            current_index = (current_index + distance) % len(WAYPOINT_PATTERN)

            remaining[pattern] -= 1
            if remaining[pattern] == 0:
                del remaining[pattern]

        return total_distance

    @timer
    def solve_test(self):
        total_distance = 0
        current_index = 0
        for p in "roygbv":
            distance = self.find_next(p, current_index)
            current_index += distance
            total_distance += distance

        self.answer_test = total_distance

    @timer
    def solve_one(self):
        total_distance = 0
        current_index = 0
        for p in self.data.strip():
            distance = self.find_next(p, current_index)
            current_index = (current_index + distance) % len(WAYPOINT_PATTERN)
            total_distance += distance

        self.answer_one = total_distance

    @timer
    def solve_two(self):
        self.answer_two = self.rearranged_distance(self.data)


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
