import pandas as pd
import numpy as np 

def article_views(views: pd.DataFrame) -> pd.DataFrame:
    result = views.loc[views['author_id']==views['viewer_id'],['author_id']]\
    .rename(columns={'author_id':'id'})\
    .drop_duplicates()\
    .sort_values(by='id')
    return result