import pandas as pd

def find_patients(patients: pd.DataFrame) -> pd.DataFrame:
    regex_pattern = r'(^| )DIAB1'
    MASK = patients['conditions'].str.contains(regex_pattern)
    return patients.loc[MASK, ['patient_id','patient_name','conditions']]