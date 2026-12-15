"""Program 20: Pandas merge joins.
Dataset note: place any required input dataset file in this folder.
"""
import pandas as pd
table1 = pd.DataFrame({"P_ID" : (1,2,3,4,5,6,7,8),
"gender" : ("male", "male", "female","female",
"female", "male", "female", "male"),
"height" : (71,73,64,64,66,69,62,72),
"weight" : (175,225,130,125,165,160,115,250)})

print(table1)
table2 = pd.DataFrame({"P_ID" : (1, 2, 4, 5, 7, 8, 9, 10),
"sex" : ("male", "male", "female","female",
"female", "male", "male", "female"),
"visits" : (1,2,4,12,2,2,1,1),
"checkup" : (1,1,1,1,1,1,0,0),
"follow_up" : (0,0,1,2,0,0,0,0)
                       })
print(table2)
combined1 = pd.merge(table1,       # First table
table2,        # Second table
how="inner",   # Merge method
on="P_ID")     # Column(s) to join on

print(combined1)
left_join = pd.merge(table1,       # First table
table2,        # Second table
how="left",   # Merge method
on="P_ID")     # Column(s) to join on

print(left_join)
right_join = pd.merge(table1,       # First table
table2,        # Second table
how="right",   # Merge method
on="P_ID")     # Column(s) to join on

print(right_join)
# An outer join keeps all key values in both data frames

outer_join = pd.merge(table1,      # First table
table2,        # Second table
how="outer",   # Merge method
on="P_ID")     # Column(s) to join on

print(outer_join)
