import os
import csv
from pathlib import Path

class day_track:

    def __init__(self):
       self.head=["ID","TASK","TIME","PROGRESS","EFFECT"]
      
       self.check_headers()
    def check_headers(self):
        my_list=[]
        try:
            with open ("my_file.csv",mode="r",newline="",encoding="utf-8") as data:
                reader=csv.DictReader(data,delimiter="|")
                if reader.fieldnames == self.head :
                 
                    pass
                else:
                    for row in reader:
                        my_list.append(row)
                        
                        
             
                    with open ("my_file.csv",mode="w",newline="",encoding="utf-8") as data:
                        writer=csv.DictWriter(data,delimiter="|",fieldnames=self.head)
                        writer.writeheader()
                        writer.writerows(my_list)
        except(FileExistsError,FileNotFoundError):
            print("unable to find the file")
                    

