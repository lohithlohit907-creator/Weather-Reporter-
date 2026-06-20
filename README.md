# 🌦️ Weather Reporter App

A Python-based Weather Reporter application that fetches real-time weather information using the OpenWeatherMap API.

This project allows users to search for any city and view detailed weather information including temperature, humidity, wind speed, pressure, and weather conditions.

---

## 🚀 Features

* Search weather by city name
* Fetch real-time weather data from OpenWeatherMap API
* Display:

  * City Name
  * Temperature
  * Feels Like Temperature
  * Humidity
  * Pressure
  * Wind Speed
  * Weather Description
* Save weather reports to a text file
* Environment variable support using `.env`
* Object-Oriented Programming (OOP) design
* API integration using Requests library

---

## 🛠 Technologies Used

* Python
* Requests
* Python Dotenv
* OpenWeatherMap API
* Object-Oriented Programming (OOP)
* File Handling

---

## 📂 Project Structure

Weather_Reporter/

├── main.py

├── README.md

├── requirements.txt

├── .gitignore

├── Weather_reporter.txt

└── .env

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/weather-reporter.git
```

### Move Into Project Folder

```bash
cd weather-reporter
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Linux / Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 API Setup

Create a free account on OpenWeatherMap and generate an API key.

Create a `.env` file:

```env
weather_api_key=YOUR_API_KEY
```

---

## ▶️ Run The Application

```bash
python main.py
```

Example:

```text
Enter city name: Bangalore
```

Output:

```text
City Name: Bangalore
Temperature: 29°C
Humidity: 65%
Wind Speed: 4.2 m/s
Description: scattered clouds
```

---

## 📄 Generated Report

The application creates:

```text
Weather_reporter.txt
```

which stores weather details from searched cities.

---

## 🧠 Concepts Practiced

This project helped me learn:

* APIs
* HTTP Requests
* Query Parameters
* JSON Parsing
* Environment Variables
* Virtual Environments
* Object-Oriented Programming
* File Handling
* Error Handling
* Python Classes and Methods

---

## 🎯 Future Improvements

* Search History
* Multiple City Reports
* 5-Day Forecast
* Weather Icons
* GUI Version with Tkinter
* Web Version with Flask

---

## 👨‍💻 Author

lohith

Built while learning Python, APIs, Object-Oriented Programming, and Backend Development.
