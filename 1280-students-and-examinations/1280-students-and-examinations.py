import pandas as pd

def students_and_examinations(students: pd.DataFrame, subjects: pd.DataFrame, examinations: pd.DataFrame) -> pd.DataFrame:
    df=students.merge(subjects, how='cross')
    cnt = examinations[['student_id','subject_name']].value_counts().reset_index(name="attended_exams")
    df = (df.merge(cnt, how='left', on=['student_id','subject_name'])).sort_values(by=['student_id','subject_name'])
    df['attended_exams'] = np.where(df['attended_exams'].isnull(),0, df['attended_exams'] )
    return df

    









