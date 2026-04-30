import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv('AirPassengers.csv', parse_dates=['Month'], index_col='Month')
data.head()


plt.plot(data)
plt.xlabel('Year')
plt.ylabel('Number of Passengers')
plt.show()

from statsmodels.tsa.api import SimpleExpSmoothing
model = SimpleExpSmoothing(data)
model_single_fit = model.fit()


forecast_single = model_single_fit.forecast(6)
print(forecast_single)


forecast_single = model_single_fit.forecast(40)
plt.plot(data, label='Original Data')
plt.plot(model_single_fit.fittedvalues, label='Fitted Values')
plt.plot(forecast_single, label='Forecast')
plt.xlabel('Year')
plt.ylabel('Number of Passengers')
plt.title('Single Exponential Smoothing')
plt.legend()
plt.show()


from statsmodels.tsa.api import Holt

model_double = Holt(data)
model_double_fit = model_double.fit()


forecast_double = model_double_fit.forecast(6)
print(forecast_double)


forecast_double = model_double_fit.forecast(40)
plt.plot(data, label='Original Data')
plt.plot(model_double_fit.fittedvalues, label='Fitted Values')
plt.plot(forecast_double, label='Forecast')
plt.xlabel('Year')
plt.ylabel('Number of Passengers')
plt.title('Double Exponential Smoothing')
plt.legend()
plt.show()


from statsmodels.tsa.api import ExponentialSmoothing

model_triple = ExponentialSmoothing(
    data, 
    seasonal_periods=12, 
    trend='add', 
    seasonal='add')

model_triple_fit = model_triple.fit()

forecast_triple = model_triple_fit.forecast(6)
print(forecast_triple)


forecast_triple = model_triple_fit.forecast(40)
plt.plot(data, label='Original Data')
plt.plot(model_triple_fit.fittedvalues, label='Fitted Values')
plt.plot(forecast_triple, label='Forecast')
plt.xlabel('Year')
plt.ylabel('Number of Passengers')
plt.title('Triple Exponential Smoothing')
plt.legend()
plt.show()