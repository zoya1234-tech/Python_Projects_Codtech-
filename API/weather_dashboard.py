import requests
import matplotlib.pyplot as plt
import seaborn as sns

API_KEY = "2edb75a59c4f1a5e049701e88dcf8ef2"

CITY = "Mumbai"

url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

response = requests.get(url)
data = response.json()

temperature = data["main"]["temp"]
feels_like = data["main"]["feels_like"]
humidity = data["main"]["humidity"]

# Data for visualization
labels = ["Temperature", "Feels Like", "Humidity"]
values = [temperature, feels_like, humidity]

# Visualization
sns.set(style="whitegrid")
plt.figure(figsize=(6,4))
sns.barplot(x=labels, y=values)

plt.title(f"Weather Data Visualization - {CITY}")
plt.ylabel("Values")
plt.show()
