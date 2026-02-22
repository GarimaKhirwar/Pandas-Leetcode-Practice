import pandas as pd

def count_salary_categories(accounts: pd.DataFrame) -> pd.DataFrame:
    conditions = [accounts['income'] < 20000,
    (20000<=accounts['income']) & (accounts['income']<=50000),
    accounts['income']>50000]
    choices = ['Low Salary', 'Average Salary', 'High Salary']
    accounts['category'] = np.select(conditions, choices)
    accounts['category'] = pd.Categorical(accounts['category'], categories=['Low Salary', 'Average Salary', 'High Salary'])
    return accounts.groupby('category', observed=False).size().reset_index(name='accounts_count')
 