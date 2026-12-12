'''
13. File Export System
Problem Statement

Application exports files in multiple formats.

Create:

abstract class Exporter

Child:

PDFExporter
ExcelExporter
CSVExporter


'''
from abc import ABC,abstractmethod

class Exporter(ABC):
    @abstractmethod
    def export(self,data):
        pass


class PDFExporter(Exporter):
    def export(self,data):
        print("Exporting data in PDF format")
        for record in data:
            print("Name:",record["name"])
            print("Marks:",record["marks"])
            print("Course:",record["course"])
        print("PDF Export Successful")

class ExcelExporter(Exporter):
    def export(self,data):
        print("Exporting data in Excel format")
        for record in data:
            print(record["name"],record["marks"],record["course"])
        print("Excel Export Successful")

class CSVExporter(Exporter):
    def export(self,data):
        print("Name,Marks,Course")
        for record in data:
            print(f"{record['name']},{record['marks']},{record['course']}")
        print("CSV Export Successful")
students=[
    {"name":"Kumkum","marks":85,"course":"Python"},
    {"name":"Riya","marks":90,"course":"Java"},
    {"name":"Priya","marks":78,"course":"SQL"}
]
pdf=PDFExporter()
excel=ExcelExporter()
csv_file=CSVExporter()

while True:
    print("\n1. PDF Export")
    print("2. Excel Export")
    print("3. CSV Export")
    print("4. Exit")
    choice=input("Enter choice: ")

    if choice=="1":
        pdf.export(students)

    elif choice=="2":
        excel.export(students)

    elif choice=="3":
        csv_file.export(students)

    elif choice=="4":
        print("Thank You")
        break
    else:
        print("Invalid Choice")

