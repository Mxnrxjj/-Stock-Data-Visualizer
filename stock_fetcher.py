import requests
import matplotlib.pyplot as plt

API_KEY = 'OI73XSL9QWMIYHRX' 
SYMBOL = 'AAPL'

url = f'https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={SYMBOL}&apikey={API_KEY}'

response = requests.get(url)
data = response.json()

if 'Time Series (Daily)' not in data:
    print("Error fetching data.")
    print("API Response:", data) 
    exit() 

time_series = data['Time Series (Daily)']


dates = list(time_series.keys())[::-1]
closes = [float(time_series[date]['4. close']) for date in dates]


plt.figure(figsize=(12, 6))
plt.plot(dates, closes)


plt.title(f'{SYMBOL} Stock Price Over Time')
plt.xlabel('Date')
plt.ylabel('Closing Price (USD)')
plt.xticks(rotation=45)
plt.gca().xaxis.set_major_locator(plt.MaxNLocator(15)) 
plt.tight_layout() 


plt.show()