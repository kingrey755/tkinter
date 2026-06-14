import tkinter as tk
import requests

def get_weather():
    city = city_entry.get()
    api_key = "8f33d1e40dabafd54cf56b6a58846baa" 
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    data = response.json()
    
    if data["cod"] == 200:
        weather_desc = data["weather"][0]["description"].capitalize()
        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]
        result_label.config(text=f"Weather: {weather_desc}\nTemperature: {temperature}°C\nHumidity: {humidity}%\nWind Speed: {wind_speed} m/s")
    else:
        result_label.config(text="City not found")

# Create the main window
root = tk.Tk()
root.title("Modern Weather App")

# Create input frame
input_frame = tk.Frame(root)
input_frame.pack(pady=20)

# Create and place widgets in input frame
city_label = tk.Label(input_frame, text="Enter city:")
city_label.grid(row=0, column=0)

city_entry = tk.Entry(input_frame, font=("Helvetica", 14))
city_entry.grid(row=0, column=1)

get_weather_button = tk.Button(input_frame, text="Get Weather", command=get_weather)
get_weather_button.grid(row=0, column=2, padx=10)

# Create result label
result_label = tk.Label(root, font=("Helvetica", 14), justify="left")
result_label.pack(pady=20)

# Run the application
root.mainloop()
