import pandas as pd

orderDetails = pd.read_excel('./excercise/2.xlsx', sheet_name='Sheet1')

# به ازای هر شماره سفارش، چه مبلغی به عنوان فروش کل داریم؟
orderDetails['OrderCost'] = orderDetails['Quantity'] * orderDetails['UnitPrice']
# 5 سفارش برتر از منظر مبلغ فروش کل کدامند؟
top5Orders = orderDetails.nlargest(5, 'OrderCost')
# رکوردهای فروشی را ببینیم که به کشور برزیل ارسال شده اند و هزینه حمل آن بیشتر از 50 دلار بوده است
orders = pd.read_excel('./excercise/orders.xlsx', sheet_name='Sheet1')
brazil_Orders_With_Freight_Bigger_Than50 = orders.query('Freight > 50 and ShipCountry == "Brazil"')


# رکوردهای فروشی راببینیم که سال سفارش آن 1997 بوده و از مسیر 2 ارسال شده اند و مربوط به کالای شماره 50 بوده است.
orders_with_product50 = orderDetails.loc[orderDetails['ProductID'] == 50, 'OrderID'].unique()
orders['OrderDate'] = pd.to_datetime(orders['OrderDate'])
filtered_Orders = orders[
    (orders['OrderDate'].dt.year == 1997) &
    (orders['ShipVia'].isin([2])) & 
    (orders['OrderID'].isin(orders_with_product50))]