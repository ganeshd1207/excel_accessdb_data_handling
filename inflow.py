import pandas as pd
import pyodbc, random
from datetime import datetime
import numpy as np

excel_file = pd.ExcelFile("Excel data\Inflow loans.xlsx")

#loop to find sheet name
for i in excel_file.sheet_names:
    if 'loan inflow' == i.strip().lower():
        sheet =pd.read_excel(excel_file,sheet_name = i)

#to drop null values
sheet.columns = sheet.columns.str.strip().str.lower()       
sheet.dropna(inplace= True)

#Access DB connection
conn = pyodbc.connect(
    r'DRIVER={Microsoft Access Driver (*.mdb, *.accdb)};'
    r'DBQ=Access DB\inflow.accdb;'
)
cursor = conn.cursor()

#loop to insert value in DB
for index, row in sheet.iterrows():
        cursor.execute("""
            INSERT INTO loans([Received date],[types of process],[obligor],[obligation])
            VALUES (?,?,?,?)
        """,row['received date'],
        row['type of process'],
        row['obligor'],
        row['obligation'])
        
conn.commit()

# Allocate perticular types of process to perticular users
sheet.loc[sheet['type of process'] == "Non Rebasic Non Poss",['processer']] = ["Ganesh Dasarathan"]
sheet.loc[sheet['type of process'] == "Re Basic mixed with attny Opinion",['processer']] = ["Sugumar Nandhanam"]


fixed_df = sheet[sheet["processer"].notnull()].copy()
# print(fixed_df,"\n")

#Remaining types of process to be equally distribute among remaining user
remaining_equal = sheet[sheet["processer"].isna()].copy()

remaining_random = sheet[sheet["processer"].isna()].copy()
# print(remaining_df)
 
processers =["A b", "Divya Ramesh","Rahul Gandhi","Loganadhan","Ramya Subramani","Sundar Somu"]

# print(range(len(remaining_df)))
# print(type(processers))

# #loop to assign equally
for i in range(len(remaining_equal)):
    assigned_person = processers[i % len(processers)]   #round-robin logic Assign items one by one in a circular order
    remaining_equal.iloc[i,remaining_equal.columns.get_loc('processer')]= assigned_person 
# print(remaining_equal) 


# loop to assign randomly
p_nan = remaining_random['processer'].isna()

remaining_random.loc[p_nan, 'processer'] = np.random.choice(["A b", "Divya Ramesh","Rahul Gandhi","Loganadhan","Ramya Subramani","Sundar Somu"],
    size=p_nan.sum()
)
print(remaining_random)

#Assigned process has been converted into excel

fix =[fixed_df,remaining_equal]
stack=pd.concat(fix,join='inner',ignore_index=True,axis=0)

today_Date = datetime.now().strftime("%d-%m-%Y_%I_%M_%p")

stack_index = stack.to_excel(f"Production_tracker_{today_Date}.xlsx",index= False,sheet_name='Tracker')
print(stack_index)

#to store the data in Access DB
for index, row in stack.iterrows():
        cursor.execute("""
            INSERT INTO trackers ([s no],[received date],[type of process],[obligor],[obligation],[processer])
            values (?,?,?,?,?,?)""",
            row['s no'],
            row['received date'],
            row['type of process'],
            row['obligor'],
            row['obligation'],
            row['processer'])
          
conn.commit()
