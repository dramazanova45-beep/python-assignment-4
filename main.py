from analytics import FileManager, DataLoader, ResultSaver, Report
from analytics.analyser import GpaAnalyser, CountryAnalyser


fm = FileManager("students.csv")

fm.check_file()
fm.create_output_folder()


dl = DataLoader("students.csv")

dl.load()
dl.preview()


analysers = [
    GpaAnalyser(dl.students),
    CountryAnalyser(dl.students)
]


print("-----------------------------")
print("Running all analysers:")
print("-----------------------------")


for a in analysers:

    print(a)

    a.analyse()
    a.print_results()


saver = ResultSaver({}, "output/result.json")

report = Report(analysers[0], saver)

report.generate()
