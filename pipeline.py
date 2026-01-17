import sys
import pandas as pd

print("arguments", sys.argv)

month = int(sys.argv[1])

print(f"Loading data for month: {month}")
df = pd.DataFrame({'A':[1,2,3], 'B':[4,5,6]}) 
print(df) 

df.to_parquet(f"data_month_{month}.parquet")