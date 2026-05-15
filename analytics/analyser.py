class DataAnalyser:

    def __init__(self, students):

        self.students = students
        self.result = {}

    def analyse(self):

        print("Not implemented — use a child class")

    def print_results(self):

        for key, value in self.result.items():
            print(f"{key}: {value}")

    def __str__(self):

        return f"DataAnalyser: base class, {len(self.students)} students"


class GpaAnalyser(DataAnalyser):

    def __init__(self, students):

        super().__init__(students)

    def analyse(self):

        gpas = list(
            map(lambda x: float(x["GPA"]), self.students)
        )

        high = list(
            filter(lambda x: float(x["GPA"]) > 3.5, self.students)
        )

        self.result = {
            "total_students": len(self.students),
            "average_gpa": round(sum(gpas) / len(gpas), 2),
            "max_gpa": max(gpas),
            "min_gpa": min(gpas),
            "high_performers": len(high)
        }

    def print_results(self):

        print("==============================")
        print("GPA ANALYSIS REPORT")
        print("==============================")

        super().print_results()

        print("==============================")

    def __str__(self):

        return f"GpaAnalyser: GPA Statistics, {len(self.students)} students"


class CountryAnalyser(DataAnalyser):

    def analyse(self):

        countries = list(
            map(lambda x: x["country"], self.students)
        )

        self.result = {
            "total_students": len(self.students),
            "total_countries": len(set(countries))
        }

    def print_results(self):

        print("==============================")
        print("COUNTRY ANALYSIS REPORT")
        print("==============================")

        super().print_results()

        print("==============================")

    def __str__(self):

        return f"CountryAnalyser: Country Analysis, {len(self.students)} students" 