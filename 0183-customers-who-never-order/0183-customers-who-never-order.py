import pandas as pd

def find_customers(customers: pd.DataFrame, orders: pd.DataFrame) -> pd.DataFrame:
    df_joined = customers.merge(orders, how='left', 
    left_on='id', right_on = 'customerId', suffixes=('_c','_o'))
    mask = df_joined['id_o'].isnull()
    result = df_joined[mask][['name']].rename(columns={'name':'Customers'})
    return result
