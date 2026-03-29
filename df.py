import pandas as pd
from datetime import datetime
import numpy as np

from inflow import sheet

print(sheet)

mask = ((sheet['type of process'] == "Non Rebasic Non Poss") | 
        (sheet['type of process'] == "Re Basic mixed with attny Opinion")
)

sheet.loc[mask,'processor'] = np.random.choice(
    ["Ganesh","Suuu"],
    size= mask.sum())

print(sheet)





















# data={'name':['a','b','c'],
#       'age':[1,2,3]
#       }

# today_Date = datetime.now().strftime("%d-%m-%Y_%I_%M_%p")
# df =pd.DataFrame(data)
# # path = "Excel data\"

# df.to_excel(f"df_{today_Date}.xlsx", sheet_name="df", index=False)
