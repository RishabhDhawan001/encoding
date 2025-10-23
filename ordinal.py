import pandas as pd
import numpy as np
df = pd.read_csv(r"C:\Users\DeLL\Desktop\college\adult.csv.zip")
columns=["Preschool", "1st-4th", "5th-6th", "7th-8th", "9th", "10th", "11th","12th", "HS-grad", "Some-college", "Assoc-acdm", "Assoc-voc","Bachelors", "Masters", "Doctorate"]
education_mapping={}
for i in range(len(columns)):
    education_mapping[columns[i]]=i
if 'education' in df.columns:
    encoding=[]
    for a in df['education']:
        if a in education_mapping:
            encoding.append(education_mapping[a])
        else:
            encoding.append(-1)
    df['education_ordinal']=encoding
for col in ['sex','race']:
    if col in df.columns:
        unique=[]
        for a in df[col]:
            if pd.notnull(a) and a not in unique:
                unique.append(a)
        for b in unique:
            df[f'{col}_{b}']=[1 if x == b else 0 for x in df[col]]
for col in ['age','hours-per-week']:
    if col in df.columns:
        val=[x for x in df[col] if pd.notnull(x)]
        c=0
        for a in val:
            c += a
        mean=c/len(val)
        sortedval=sorted(val)
        d=len(sortedval)
        if d==0:
            median=0
        elif d%2==1:
            median=sortedval[d//2]
        else:
            median=(sortedval[d//2-1]+sortedval[d//2])/2
        e={}
        for a in val:
            e[a]=e.get(a,0)+1
        max=0
        mode=None
        for k in e:
            if e[k]>max:
                max_count=e[k]
                mode=k
        df[f'{col}_mean']=[mean if pd.isnull(x) else x for x in df[col]]
        df[f'{col}_median']=[median if pd.isnull(x) else x for x in df[col]]
        df[f'{col}_mode']=[mode if pd.isnull(x) else x for x in df[col]]
df.to_csv('adult_processed.csv', index=False)
