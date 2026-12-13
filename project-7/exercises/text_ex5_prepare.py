import pytest
import pandas as pd

df1 = pd.DataFrame({
    "student":['Ava','Bob','Charlie',"David"],
    "major":['CS','IS','Science','CS'],
    "exam1":[90,90,80,60],
    "exam2":[100,80,70,'NaN'],
    "project":[80,'NaN',90,70],
    "attendance":[1,1,1,0]
})
df2 = pd.DataFrame({
    "student":['Ava','Bob','Charlie',"David"],
    "major":['CS','IS','Science','CS'],
    "exam1":[90,90,80,60],
    "exam2":['NaN',80,70,70],
    "project":[80,90,90,70],
    "attendance":[1,1,1,1]
})
def test_prepare(df1):
    assert prepare(df1)
    assert prepare(df2)