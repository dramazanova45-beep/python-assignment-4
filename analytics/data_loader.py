import csv


class DataLoader:

    def __init__(self, filename):

        self.filename = filename
        self.students = []

    def load(self):

        try:

            with open(self.filename, "r", encoding="utf-8") as file:

                reader = csv.DictReader(file)

                for row in reader:
                    self.students.append(row)

            print("CSV loaded successfully")

        except FileNotFoundError:

            print("CSV file not found")

    def preview(self):

        print("Preview:")

        for student in self.students[:5]:
            print(student)   