import pandas as pd
import os
data={
    'Name':['Alice','Bob','Charlie','David'],
    'Age':[25,30,35,40],
    'City':['NewYork','Los Angeles','Chicago','Houston'],
}
#data
df=pd.DataFrame(data)
data_dir='data'
os.makedirs(data_dir,exist_ok=True)
#we have to save the file in csv format
file_path=os.path.join(data_dir,'data.csv')
df.to_csv(file_path,index=False)
print(f"data saved to {file_path}")