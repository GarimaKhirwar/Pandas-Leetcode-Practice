import pandas as pd

def second_highest_salary(employee: pd.DataFrame) -> pd.DataFrame:
    unique_salary = employee['salary'].unique()
    sort_salary = sorted(unique_salary , reverse=True)
    if len(unique_salary)<2:
        return pd.DataFrame({'SecondHighestSalary': [None]})
    return pd.DataFrame({'SecondHighestSalary': [sort_salary[1]]})
