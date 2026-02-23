import pandas as pd

def find_managers(employee: pd.DataFrame) -> pd.DataFrame:
    df = employee.merge(employee, how='inner', left_on= "id" , right_on="managerId", suffixes=("_emp","_man"))
    df['count'] = df.groupby("managerId_man").transform('size')
    result =  df.loc[df['count']>=5,['name_emp','id_emp']].drop_duplicates()
    result.rename(columns={'name_emp':'name'}, inplace=True)
    return result[['name']]
    

