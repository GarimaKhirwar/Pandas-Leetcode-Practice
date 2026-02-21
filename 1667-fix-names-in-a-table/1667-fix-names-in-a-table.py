import pandas as pd

def fix_names(users: pd.DataFrame) -> pd.DataFrame:
    def name(name):
        name = name[0].upper() + name[1:].lower()
        return name

    users['name'] = users['name'].apply(name)
    return users.sort_values(by= 'user_id')