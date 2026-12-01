import os
import csv
from pathlib import Path
import flet as ft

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

    def menu(self,page:ft.Page):
        page.title="DAY TRACKER"
        text1 = ft.Text("*" * 10 + " DAY TRACKER " + "*" * 10)
        text2=ft.Text("WELCOME TO THE APPLICATION\nPLEASE CHOOSE AN OPTION:")
        text3=ft.Text("1 — Add New Task — ثبت کار جدید")
        text4=ft.Text("2 — Daily Tasks — مشاهده کارهای روزانه")
        text5=ft.Text("3 — Edit Task — ویرایش کار")
        text6=ft.Text("4 — Delete Task — حذف کار")
        text7=ft.Text("5 — Task History — سوابق کارها")
        text8=ft.Text("6 — Daily Report — گزارش روزانه")
        text9=ft.Text("7 — Life Progress — درصد پیشرفت زندگی")
        text10=ft.Text("8 — Settings")
        text11=ft.Text("0 — Exit")
        choose = ft.TextField(label="PLEASE ENTER AN OPTION NUMBER")
        def choose_option(event):
            option = choose.value

            if option == "1":
                self.add()

            elif option == "2":
                self.tasks()

            elif option == "3":
                self.edit_()

            elif option == "4":
                self.delete_()

            elif option == "5":
                self.history_()

            elif option == "6":
                self.daily_report()

            elif option == "7":
                self.life_p()

            elif option == "8":
                self.sett_()

            elif option == "0":
                print("Thank you for using Day Tracker!")

            else:
                print("Invalid input")
        button=ft.Button("submit",on_click=choose_option)
        cl=ft.Column(controls=[text1,text2,text3,text4,text5,text6,text7,text8,text9,text10,text11,choose,button])

        
        

        page.add(cl)

       

            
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