from src.services.BaseSolution import BaseSolution, timer, SOLUTIONS


# https://adventofcode.com/2026/day/1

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
        pass

    @timer
    def solve_test(self):
        ids = self.get_ids()
        sorted_ids =  sorted(ids.items(), key=lambda x: x[1], reverse=False)
        least_three = sorted_ids[:3]
        self.answer_test = int(least_three[0][0]) * int(least_three[1][0]) * int(least_three[2][0])

    def get_ids(self):
        ids = {}
        for line in self.data.splitlines():
            ids[line] = ids.get(line, 0) + 1
        return ids

    @timer
    def solve_one(self):
        ids = self.get_ids()
        sorted_ids =  sorted(ids.items(), key=lambda x: x[1], reverse=True)
        first_three = sorted_ids[:3]
        self.answer_one = int(first_three[0][0]) * int(first_three[1][0]) * int(first_three[2][0])

    @timer
    def solve_two(self):
        ids = self.get_ids()
        sorted_ids =  sorted(ids.items(), key=lambda x: x[1], reverse=False)
        least_three = sorted_ids[:3]
        self.answer_two = int(least_three[0][0]) * int(least_three[1][0]) * int(least_three[2][0])


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
