# سلام و ارادت مهندس جان
# برای تمرین اول جلسه قبل
# خیلی از مقادیر رو بی جهت بصورت پرت تشخیص میده فانکشنه LocalOutlierFactor
# این کدم هست:
from sklearn.neighbors import LocalOutlierFactor
from sklearn.preprocessing import OrdinalEncoder
import pandas as pd
import numpy as np

orders = pd.read_excel('orders.xlsx')

numeric_orders = orders.copy()

oe = OrdinalEncoder()

for col in orders.columns:
    col_data = orders[col]

    # اگر ترکیبی از نوع عددی و رشته وجود دارد، کل ستون را به str تبدیل کن
    if col_data.map(type).nunique() > 1:
        col_data = col_data.astype(str)

    # اگر نوع داده object یا string است → تبدیل به ordinal
    if col_data.dtype == 'object' or pd.api.types.is_categorical_dtype(col_data):
        numeric_orders[col] = oe.fit_transform(col_data.astype(str).to_frame())
    else:
        numeric_orders[col] = col_data

# حالا بررسی آوت‌لایر برای هر ستون
lof = LocalOutlierFactor()
outlier_columns = []

for col in numeric_orders.columns:
    x = numeric_orders[[col]].values
    preds = lof.fit_predict(x)
    if np.any(preds == -1):
        outlier_columns.append(col)

print("ستون‌هایی که آوت‌لایر دارند:")
print(outlier_columns)





from sklearn.preprocessing import Normalizer
import pandas as pd

n = Normalizer()
orders = pd.read_excel('orders.xlsx')
data3 = n.fit_transform(orders[['OrderID', 'EmployeeID', 'ShipVia', 'Freight']])