import pandas as pd

def valid_emails(users: pd.DataFrame) -> pd.DataFrame:
    regex_pattern = r'^[A-Za-z][A-Za-z0-9._-]*@leetcode\.com$'
    mask = users['mail'].str.match(regex_pattern)
    return users.loc[mask,['user_id','name','mail']]
