import pandas as pd

def nth_highest_salary(employee: pd.DataFrame, N: int) -> pd.DataFrame:
    unique_salary = employee['salary'].drop_duplicates().sort_values(ascending = False)
    return pd.DataFrame({f'getNthHighestSalary({N})': [unique_salary.iloc[N-1] if 0< N <= len(unique_salary) else None]})


    