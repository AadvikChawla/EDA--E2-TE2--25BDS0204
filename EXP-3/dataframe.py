import pandas as pd
import numpy as np

#python course data
df1PY=pd.DataFrame({
    'StudentID':[101,103,105,107,109,111,113,115,117,119,121,123,125],
    'ScorePY':[78,65,89,92,56,74,81,69,95,77,84,61,88]
})

df2PY=pd.DataFrame({
    'StudentID':[102,104,106,108,110,112,114,116,118,120,122,124],
    'ScorePY':[82,71,68,90,76,85,59,93,72,87,64,79]
})

#data science course data
df1DS=pd.DataFrame({
    'StudentID':[101,102,104,105,107,108,110,112,114,116,118,120,126],
    'ScoreDS':[85,73,91,67,88,76,82,94,63,79,86,70,90]
})

df2DS=pd.DataFrame({
    'StudentID':[103,106,109,111,113,115,117,119,121,127,128,129],
    'ScoreDS':[74,89,65,92,77,81,69,95,72,84,68,87]
})

#combining python data
dfPY=pd.concat([df1PY,df2PY],ignore_index=True)

#combining data science data
dfDS=pd.concat([df1DS,df2DS],ignore_index=True)

print("Python Course:")
print(dfPY)

print("\nData Science Course:")
print(dfDS)

#horizontal concatenation
df=pd.concat([dfPY,dfDS],axis=1)
print("\nConcatenation:")
print(df)

#inner merge
df=dfPY.merge(dfDS,how='inner',on='StudentID')
print("\nInner Merge:")
print(df)

#left merge
df=dfPY.merge(dfDS,how='left',on='StudentID')
print("\nLeft Merge:")
print(df)

#right merge
df=dfPY.merge(dfDS,how='right',on='StudentID')
print("\nRight Merge:")
print(df)