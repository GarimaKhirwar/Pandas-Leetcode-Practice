import pandas as pd

def calculate_special_bonus(employees: pd.DataFrame) -> pd.DataFrame:
    mask = ( employees['employee_id']%2 != 0 ) & ( employees['name'].str[0] != 'M')
    employees['bonus'] = np.where(mask, employees['salary'], 0 )
    return employees.loc[:,['employee_id', 'bonus']].sort_values(by='employee_id')