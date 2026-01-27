import pandas as pd

def getDataframeSize(players: pd.DataFrame) -> List[int]:
    rows_cols = list(players.shape)
    return rows_cols
