import tkinter as tk
from tkinter import messagebox
import requests
import json

class WeatherApp:
    def __init__(self, master):
        self.master = master
        self.master.title("Weather App")
        self.master.geometry("400x500")
        
        # Replace with your OpenWeatherMap API key
        self.api_key = "YOUR_API_KEY"  
        
        self.create_widgets()

    def create_widgets(self):
        # City entry
        self.city_label = tk.Label(self.master, text="Enter City:", font=('Arial', 14))
        self.city_label.pack(pady=10)

        self.city_entry = tk.Entry(self.master, font=('Arial', 14))
        self.city_entry.pack(pady=10)

        # Search button
        self.search_button = tk.Button(self.master, text="Get Weather", command=self.get_weather, font=('Arial', 12))
        self.search_button.pack(pady=10)

        # Weather info display
        self.info_frame = tk.Frame(self.master)
        self.info_frame.pack(pady=20)

        # Temperature
        self.temp_label = tk.Label(self.info_frame, text="", font=('Arial', 20))
        self.temp_label.pack()

        # Weather description
        self.desc_label = tk.Label(self.info_frame, text="", font=('Arial', 16))
        self.desc_label.pack()

        # Additional info
        self.additional_label = tk.Label(self.info_frame, text="", font=('Arial', 12))
        self.additional_label.pack()

    def get_weather(self):
        city = self.city_entry.get()
        if not city:
            messagebox.showerror("Error", "Please enter a city name")
            return

        try:
            # Make API request
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={self.api_key}&units=metric"
            response = requests.get(url)
            data = json.loads(response.text)

            if response.status_code == 200:
                # Extract weather information
                temp = data['main']['temp']
                desc = data['weather'][0]['description']
                humidity = data['main']['humidity']
                wind_speed = data['wind']['speed']

                # Update display
                self.temp_label.config(text=f"{temp:.1f}°C")
                self.desc_label.config(text=desc.capitalize())
                self.additional_label.config(text=f"Humidity: {humidity}%\nWind Speed: {wind_speed} m/s")
            else:
                messagebox.showerror("Error", f"Error: {data['message']}")

        except Exception as e:
            messagebox.showerror("Error", f"Error fetching weather data: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()