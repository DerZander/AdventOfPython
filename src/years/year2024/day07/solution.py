import sympy

from src.services.BaseSolution import BaseSolution, timer, SOLUTIONS


# https://adventofcode.com/2024/day/7

class Solution(BaseSolution):
    def __init__(self):
        super().__init__()
        self.answer_test = 0
        self.answer_one = 0
        self.answer_two = 0
        self.data = None
        self.entries = []
        self.total_calibration_result = 0

    def setup(self):
        if self.current_solution == SOLUTIONS.TEST:
            self.data = self.input_test_data
        elif self.current_solution == SOLUTIONS.ONE:
            self.data = self.input_data
        elif self.current_solution == SOLUTIONS.TWO:
            self.data = self.input_data
        pass

    def generate_entries(self):
        operator = "+"
        for line in open(self.input_file, "r").readlines():
            line = line.strip()
            ab = line.split(": ")[1].split(" ")
            c = line.split(": ")[0]
            entry = {
                "numbers": [int(i) for i in ab],
                "calculations": [],
                "test_value": int(c),
            }
            for i in range(len(ab)-1):
                


                if operator == "+":
                    operator = "*"
                else:
                    operator = "+"





            self.entries.append(entry)

            
    #
    # def check_operators(self, entry):
    #     if entry["a"] + entry["b"] == entry["c"]:
    #         entry["operators"].append("+")
    #
    #     if entry["a"] * entry["b"] == entry["c"]:
    #         entry["operators"].append("*")


    def main(self):
        for entry in self.entries:
            # self.check_operators(entry)
            print(entry)

    @timer
    def solve_test(self):
        result = sympy.sympify("81+(40*27)")
        result += sympy.sympify("(81*40)+27")
        print(result)
        # self.generate_entries()
        # self.main()
        self.answer_test = 0

    @timer
    def solve_one(self):
        self.answer_one = ""

    @timer
    def solve_two(self):
        self.answer_two = ""


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
