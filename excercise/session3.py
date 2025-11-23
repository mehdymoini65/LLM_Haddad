# سلام و ارادت
# تمرین جلسه سوم:
import pandas as pd
from sklearn.feature_selection import SelectKBest , f_classif
from sklearn.preprocessing import OrdinalEncoder

data = pd.read_csv('./excercise/titanic.csv')

fs = SelectKBest(score_func= f_classif , k = 'all')
oe = OrdinalEncoder()
data['Ticket'] = oe.fit_transform(data['Ticket'].to_frame())
data.info()
data.dropna(inplace=True)
x = data[['Age', 'Fare', 'Ticket']]
y = data['Survived']
fs.fit(x, y)
x2 = fs.transform(x)
print(fs.scores_)

# [12.49163877  3.32159688  0.05107258]
# Age گزینه بهتریست نسبت به Fare و Ticket برای پیش‌بینی بقا


# قسمت ریکرسیو در فیچر سلکشن:

import pandas as pd
from sklearn.feature_selection import RFE
from sklearn.tree import DecisionTreeRegressor
from sklearn.preprocessing import OrdinalEncoder

data = pd.read_csv('./excercise/titanic.csv')
oe = OrdinalEncoder()
data.dropna(inplace=True)
data['Ticket'] = oe.fit_transform(data['Ticket'].to_frame())

numeric_titanic = data.copy()
for col in data.columns:
    col_data = data[col]

    # اگر ترکیبی از نوع عددی و رشته وجود دارد، کل ستون را به str تبدیل کن
    if col_data.map(type).nunique() > 1:
        col_data = col_data.astype(str)

    # اگر نوع داده object یا string است → تبدیل به ordinal
    if col_data.dtype == 'object' or pd.api.types.is_categorical_dtype(col_data):
        numeric_titanic[col] = oe.fit_transform(col_data.astype(str).to_frame())
    else:
        numeric_titanic[col] = col_data

rfe = RFE(estimator= DecisionTreeRegressor(), n_features_to_select= 4)
x = numeric_titanic.iloc[:,2:11]  # Age, Fare, Ticket
y = numeric_titanic['Survived']
rfe.fit(x,y)
x2 = rfe.transform(x)
print(rfe.get_feature_names_out())
# ['Sex' 'Age' 'Ticket' 'Cabin']
print(rfe.support_)
# [False False  True  True False False  True False  True]
print(rfe.ranking_)
# [4 2 1 1 6 5 1 3 1]