import pandas as pd
import os


#ETL process
print("Reading Data...")
df = pd.read_csv('scores.csv',sep=';', delimiter=None, header='infer')
print("Show not processed Dataset")
print(df.head(3))
#ZONE;P1;P2;FINAL;SCORE;CLASI Current Colums
#We drop some fields
print("Dropping Unnecesary Columns...")
df = df.drop(columns=['SCORE', 'CLASI'])

print("Fixing Column Types...")
df.FINAL = df.FINAL.astype(int)
print("done")

#Just removes unnecesary fields
print("Generating Cleaned Data...")
df.to_csv("scores_processed.csv",index=False,sep=';')
print("done")

print("Show new Dataset")
print(df.head(3))

#READING PROCESSED DATA
print("Reading Data...")
df = pd.read_csv('scores_processed.csv',sep=';', delimiter=None, header='infer')
print("done")

print(df.head(5))

print("Preparing Experiments Sub Dataset...",end="")
feature_cols = ["ZONE","P1","P2"]
X = df.loc[:, feature_cols]
y = df.FINAL
print("done")

print("Generating model...",end="")
import numpy as np
from sklearn.linear_model import LinearRegression

clf = LinearRegression().fit(X, y)
print("prediction",clf.predict([[25,19,18]]),end="")
print("done")

print("Generating model...",end="")
from joblib import dump
dump(clf, 'scores.model')
#change here the bucket
print("done")