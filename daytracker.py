import os
import csv
from pathlib import Path

class day_track:

    def __init__(self):
        self.head = ["ID", "TASK", "TIME", "PROGRESS", "EFFECT"]
        self.file = "my_file.csv"
        self.check_headers()

    def check_headers(self):
        my_list = []

        if not os.path.exists(self.file):
            with open(self.file, mode="w", newline="", encoding="utf-8") as data:
                writer = csv.DictWriter(data, delimiter="|", fieldnames=self.head)
                writer.writeheader()
            return

        try:
            with open(self.file, mode="r", newline="", encoding="utf-8") as data:
                reader = csv.DictReader(data, delimiter="|")

                if reader.fieldnames == self.head:
                    return

                for row in reader:
                    my_list.append(row)

            with open(self.file, mode="w", newline="", encoding="utf-8") as data:
                writer = csv.DictWriter(
                    data,
                    delimiter="|",
                    fieldnames=self.head,
                    extrasaction="ignore"
                )
                writer.writeheader()
                writer.writerows(my_list)

        except (FileNotFoundError, PermissionError):
            print("Unable to access the file")

    def menu(self):

        while True:
            print("*" * 30, "DAY TRACKER", "*" * 30)
            print("WELCOME TO THE APPLICATION\nPLEASE CHOOSE AN OPTION:")
            print("1 — Add New Task — ثبت کار جدید")
            print("2 — Daily Tasks — مشاهده کارهای روزانه")
            print("3 — Edit Task — ویرایش کار")
            print("4 — Delete Task — حذف کار")
            print("5 — Task History — سوابق کارها")
            print("6 — Daily Report — گزارش روزانه")
            print("7 — Life Progress — درصد پیشرفت زندگی")
            print("8 — Settings")
            print("0 — Exit")

            choose = input("PLEASE ENTER AN OPTION NUMBER: (ex:1) ")

            if choose == "1":
                self.add()

            elif choose == "2":
                self.tasks()

            elif choose == "3":
                self.edit_()

            elif choose == "4":
                self.delete_()

            elif choose == "5":
                self.history_()

            elif choose == "6":
                self.report()

            elif choose == "7":
                self.life_p()

            elif choose == "8":
                self.sett_()

            elif choose == "0":
                print("Thank you for using Day Tracker!")
                break

            else:
                print("Invalid input. Please enter a correct option.")