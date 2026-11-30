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
                self.daily_report()

            elif choose == "7":
                self.life_p()

            elif choose == "8":
                self.sett_()

            elif choose == "0":
                print("Thank you for using Day Tracker!")
                break

            else:
                print("Invalid input. Please enter a correct option.")
    def add(self):
        MY_NEW_LIST = []

        TASK_TO_ADD = input("PLEASE ENTER THE NEW TASK: ")
        time_todo = input("PLEASE ENTER WHEN TO DO THIS TASK: ")
        EFECT_ = input("PLEASE ENTER THE EFFECT (GOOD-FAIRLY-BAD): ")

        new_task = TASK_TO_ADD.lower()
        new_effect = EFECT_.lower()

        MY_NEW_LIST.append({
            "ID": self.get_next_id(),
            "TASK": new_task,
            "TIME": time_todo,
            "PROGRESS": "not started",
            "EFFECT": new_effect
        })

        with open(self.file, mode="a", newline="", encoding="utf-8") as data:
            writer = csv.DictWriter(
                data,
                delimiter="|",
                fieldnames=self.head
            )
            writer.writerow(MY_NEW_LIST[0])
    def get_next_id(self):
        with open(self.file, mode="r", newline="", encoding="utf-8") as data:
            reader = csv.DictReader(data, delimiter="|")
            max_id=0
            for row in reader:
                if int(row["ID"])>max_id:
                    max_id = int(row["ID"])
            return str(max_id+1)
    def daily_report(self):
        update_list = []
        tik_ = input("PLEASE ENTER TASK NAME OR ID: ").strip()

        found = False

        with open(self.file, mode="r", newline="", encoding="utf-8") as data:
            reader = csv.DictReader(data, delimiter="|")

            for row in reader:

                if row["ID"] == tik_ or row["TASK"] == tik_.lower():

                    found = True

                    while True:
                        progress = input("PLEASE ENTER PROGRESS PERCENTAGE (0-100): ")

                        if progress.isdigit() and 0 <= int(progress) <= 100:
                            break

                        print("INVALID INPUT! ENTER A NUMBER BETWEEN 0 AND 100.")

                    updatee = {
                        "ID": row["ID"],
                        "TASK": row["TASK"],
                        "TIME": row["TIME"],
                        "PROGRESS": progress,
                        "EFFECT": row["EFFECT"]
                    }

                    update_list.append(updatee)

                else:
                    update_list.append(row)

        if not found:
            print("TASK NOT FOUND!")
            return

        with open(self.file, mode="w", newline="", encoding="utf-8") as d:
            writer = csv.DictWriter(
                d,
                delimiter="|",
                fieldnames=self.head
            )

            writer.writeheader()
            writer.writerows(update_list)

        print("PROGRESS UPDATED SUCCESSFULLY!")