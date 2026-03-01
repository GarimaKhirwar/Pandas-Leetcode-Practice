import pandas as pd

def sales_person(sales_person: pd.DataFrame, company: pd.DataFrame, orders: pd.DataFrame) -> pd.DataFrame:
    df=sales_person.merge(orders, how = 'left', on='sales_id').merge(company, how='left', on = 'com_id', suffixes=('_so','_com'))
    red_sales_id = df.loc[df['name_com']=='RED','sales_id']
    result = df[~df['sales_id'].isin(red_sales_id)][['name_so']].drop_duplicates().rename({'name_so':'name'}, axis=1)
    return result
    


