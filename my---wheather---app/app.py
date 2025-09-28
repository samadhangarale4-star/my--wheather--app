

import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------
st.set_page_config(
    page_title="Indian Weather Dashboard",
    page_icon="🇮🇳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------
# BACKEND DATA: 100 POPULAR INDIAN CITIES
# ---------------------------------
# This dictionary contains city names and their coordinates.
CITIES = {
    "Mumbai": {"lat": 19.0760, "lon": 72.8777},
    "Delhi": {"lat": 28.7041, "lon": 77.1025},
    "Bangalore": {"lat": 12.9716, "lon": 77.5946},
    "Kolkata": {"lat": 22.5726, "lon": 88.3639},
    "Chennai": {"lat": 13.0827, "lon": 80.2707},
    "Hyderabad": {"lat": 17.3850, "lon": 78.4867},
    "Pune": {"lat": 18.5204, "lon": 73.8567},
    "Ahmedabad": {"lat": 23.0225, "lon": 72.5714},
    "Surat": {"lat": 21.1702, "lon": 72.8311},
    "Jaipur": {"lat": 26.9124, "lon": 75.7873},
    "Lucknow": {"lat": 26.8467, "lon": 80.9462},
    "Kanpur": {"lat": 26.4499, "lon": 80.3319},
    "Nagpur": {"lat": 21.1458, "lon": 79.0882},
    "Indore": {"lat": 22.7196, "lon": 75.8577},
    "Thane": {"lat": 19.2183, "lon": 72.9781},
    "Bhopal": {"lat": 23.2599, "lon": 77.4126},
    "Visakhapatnam": {"lat": 17.6868, "lon": 83.2185},
    "Patna": {"lat": 25.5941, "lon": 85.1376},
    "Vadodara": {"lat": 22.3072, "lon": 73.1812},
    "Ghaziabad": {"lat": 28.6692, "lon": 77.4538},
    "Ludhiana": {"lat": 30.9010, "lon": 75.8573},
    "Agra": {"lat": 27.1767, "lon": 78.0081},
    "Nashik": {"lat": 19.9975, "lon": 73.7898},
    "Faridabad": {"lat": 28.4089, "lon": 77.3178},
    "Meerut": {"lat": 28.9845, "lon": 77.7064},
    "Rajkot": {"lat": 22.3039, "lon": 70.8022},
    "Varanasi": {"lat": 25.3176, "lon": 82.9739},
    "Srinagar": {"lat": 34.0837, "lon": 74.7973},
    "Aurangabad": {"lat": 19.8762, "lon": 75.3433},
    "Dhanbad": {"lat": 23.7957, "lon": 86.4304},
    "Amritsar": {"lat": 31.6340, "lon": 74.8723},
    "Navi Mumbai": {"lat": 19.0330, "lon": 73.0297},
    "Allahabad": {"lat": 25.4358, "lon": 81.8463},
    "Ranchi": {"lat": 23.3441, "lon": 85.3096},
    "Howrah": {"lat": 22.5958, "lon": 88.3104},
    "Coimbatore": {"lat": 11.0168, "lon": 76.9558},
    "Jabalpur": {"lat": 23.1815, "lon": 79.9864},
    "Gwalior": {"lat": 26.2183, "lon": 78.1828},
    "Vijayawada": {"lat": 16.5062, "lon": 80.6480},
    "Jodhpur": {"lat": 26.2389, "lon": 73.0243},
    "Madurai": {"lat": 9.9252, "lon": 78.1198},
    "Raipur": {"lat": 21.2514, "lon": 81.6296},
    "Kota": {"lat": 25.2138, "lon": 75.8648},
    "Guwahati": {"lat": 26.1445, "lon": 91.7362},
    "Chandigarh": {"lat": 30.7333, "lon": 76.7794},
    "Solapur": {"lat": 17.6599, "lon": 75.9064},
    "Hubli": {"lat": 15.3647, "lon": 75.1240},
    "Mysore": {"lat": 12.2958, "lon": 76.6394},
    "Tiruchirappalli": {"lat": 10.7905, "lon": 78.7047},
    "Bareilly": {"lat": 28.3670, "lon": 79.4304},
    "Aligarh": {"lat": 27.8974, "lon": 78.0880},
    "Tiruppur": {"lat": 11.1085, "lon": 77.3411},
    "Moradabad": {"lat": 28.8386, "lon": 78.7768},
    "Jalandhar": {"lat": 31.3260, "lon": 75.5762},
    "Bhubaneswar": {"lat": 20.2961, "lon": 85.8245},
    "Salem": {"lat": 11.6643, "lon": 78.1460},
    "Warangal": {"lat": 17.9689, "lon": 79.5941},
    "Guntur": {"lat": 16.3067, "lon": 80.4365},
    "Bhiwandi": {"lat": 19.2967, "lon": 73.0631},
    "Saharanpur": {"lat": 29.9719, "lon": 77.5480},
    "Gorakhpur": {"lat": 26.7606, "lon": 83.3732},
    "Bikaner": {"lat": 28.0229, "lon": 73.3119},
    "Amravati": {"lat": 20.9374, "lon": 77.7796},
    "Noida": {"lat": 28.5355, "lon": 77.3910},
    "Jamshedpur": {"lat": 22.8046, "lon": 86.2029},
    "Bhilai": {"lat": 21.2144, "lon": 81.3392},
    "Cuttack": {"lat": 20.4625, "lon": 85.8828},
    "Firozabad": {"lat": 27.1592, "lon": 78.3963},
    "Kochi": {"lat": 9.9312, "lon": 76.2673},
    "Dehradun": {"lat": 30.3165, "lon": 78.0322},
    "Durgapur": {"lat": 23.5204, "lon": 87.3119},
    "Asansol": {"lat": 23.6739, "lon": 86.9524},
    "Rourkela": {"lat": 22.2604, "lon": 84.8536},
    "Nanded": {"lat": 19.1383, "lon": 77.3202},
    "Kolhapur": {"lat": 16.7050, "lon": 74.2433},
    "Ajmer": {"lat": 26.4499, "lon": 74.6399},
    "Gulbarga": {"lat": 17.3297, "lon": 76.8343},
    "Jamnagar": {"lat": 22.4707, "lon": 70.0577},
    "Ujjain": {"lat": 23.1793, "lon": 75.7849},
    "Loni": {"lat": 28.7533, "lon": 77.2831},
    "Siliguri": {"lat": 26.7271, "lon": 88.3953},
    "Jhansi": {"lat": 25.4484, "lon": 78.5685},
    "Ulhasnagar": {"lat": 19.2217, "lon": 73.1595},
    "Jammu": {"lat": 32.7266, "lon": 74.8570},
    "Sangli": {"lat": 16.8524, "lon": 74.5815},
    "Erode": {"lat": 11.3410, "lon": 77.7172},
    "Belgaum": {"lat": 15.8497, "lon": 74.4977},
    "Mangalore": {"lat": 12.9141, "lon": 74.8560},
    "Ambattur": {"lat": 13.1143, "lon": 80.1548},
    "Tirunelveli": {"lat": 8.7139, "lon": 77.7567},
    "Malegaon": {"lat": 20.5478, "lon": 74.5367},
    "Gaya": {"lat": 24.7914, "lon": 85.0049},
    "Udaipur": {"lat": 24.5854, "lon": 73.7125},
    "Kurnool": {"lat": 15.8281, "lon": 78.0373},
    "Shimla": {"lat": 31.1048, "lon": 77.1734}
}


# ---------------------------------
# API KEY HANDLING
# ---------------------------------
try:
    API_KEY = st.secrets["api_key"]
except FileNotFoundError:
    st.warning("API key not found. Please create a .streamlit/secrets.toml file.", icon="⚠️")
    API_KEY = ""

# ---------------------------------
# BACKEND FUNCTIONS
# ---------------------------------
def get_weather_data(lat, lon, api_key):
    """Fetches 5-day/3-hour forecast data using latitude and longitude."""
    base_url = "https://api.openweathermap.org/data/2.5/forecast"
    params = {
        "lat": lat,
        "lon": lon,
        "appid": api_key,
        "units": "metric"
    }
    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status()
        return response.json(), None
    except requests.exceptions.HTTPError as err:
        if response.status_code == 401:
            return None, "Invalid API Key. Please check your key in the secrets.toml file."
        return None, f"An HTTP error occurred: {err}"
    except requests.exceptions.RequestException as err:
        return None, f"A network error occurred: {err}"

def process_data(data):
    """Processes the JSON data into a pandas DataFrame."""
    df = pd.DataFrame(data['list'])
    df['temp'] = df['main'].apply(lambda x: x['temp'])
    df['feels_like'] = df['main'].apply(lambda x: x['feels_like'])
    df['humidity'] = df['main'].apply(lambda x: x['humidity'])
    df['weather_description'] = df['weather'].apply(lambda x: x[0]['description'])
    df['weather_icon'] = df['weather'].apply(lambda x: x[0]['icon'])
    df['wind_speed'] = df['wind'].apply(lambda x: x['speed'])
    df['datetime'] = pd.to_datetime(df['dt'], unit='s')
    
    processed_df = df[['datetime', 'temp', 'feels_like', 'humidity', 'weather_description', 'weather_icon', 'wind_speed']]
    current_weather = processed_df.iloc[0]
    return processed_df, current_weather

# ---------------------------------
# FRONTEND - UI COMPONENTS
# ---------------------------------
def create_main_chart(df):
    """Creates an interactive Plotly chart."""
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df['datetime'], y=df['temp'], mode='lines+markers', name='Temperature (°C)', line=dict(color='orangered', width=3)))
    fig.add_trace(go.Scatter(x=df['datetime'], y=df['feels_like'], mode='lines+markers', name='Feels Like (°C)', line=dict(color='skyblue', width=3, dash='dot')))
    fig.update_layout(title='5-Day Temperature Forecast', xaxis_title='Date and Time', yaxis_title='Temperature (°C)', legend=dict(x=0.01, y=0.99), template='plotly_dark')
    return fig

def generate_advisory(current_weather):
    """Generates weather-based suggestions."""
    temp = current_weather['temp']
    desc = current_weather['weather_description']
    suggestions = []
    if 'rain' in desc or 'thunderstorm' in desc:
        suggestions.append("🌧️ It's rainy. Don't forget an umbrella if you go out.")
    if temp > 35:
        suggestions.append("🥵 It's very hot. Stay hydrated and avoid the sun during peak hours.")
    elif temp < 10:
        suggestions.append("🥶 It's chilly. Wear warm clothes.")
    if not suggestions:
        suggestions.append("☀️ The weather is pleasant. A great day to be outside!")
    return suggestions

# ---------------------------------
# STREAMLIT APP LAYOUT
# ---------------------------------
st.title("Welcome to the Indian Weather Dashboard")
st.markdown("Select a city from the list to get a detailed 5-day weather forecast.")

# --- Sidebar for Input ---
st.sidebar.title("📍 Location")
# Sort the city names alphabetically for the dropdown
sorted_cities = sorted(CITIES.keys())
selected_city = st.sidebar.selectbox("Choose a city:", sorted_cities)

if st.sidebar.button("Get Forecast", type="primary"):
    if not API_KEY:
        st.error("API Key is not set. Please add it to your .streamlit/secrets.toml file.")
    else:
        # Get lat and lon from our backend dictionary
        city_coords = CITIES[selected_city]
        lat, lon = city_coords['lat'], city_coords['lon']
        
        with st.spinner(f"Fetching weather for {selected_city}..."):
            data, error_message = get_weather_data(lat, lon, API_KEY)
            
            if error_message:
                st.error(error_message)
            else:
                df, current = process_data(data)
                
                # Current Weather Dashboard
                st.subheader(f"Current Weather in {selected_city}")
                icon_url = f"http://openweathermap.org/img/wn/{current['weather_icon']}@2x.png"
                
                col1, col2, col3, col4 = st.columns(4)
                col1.metric("Temperature", f"{current['temp']:.1f} °C", f"{current['feels_like']:.1f} °C")
                col2.metric("Humidity", f"{current['humidity']}%")
                col3.metric("Wind", f"{current['wind_speed']:.1f} m/s")
                with col4:
                    st.image(icon_url, width=80)
                    st.caption(current['weather_description'].title())
                
                st.divider()

                # 5-Day Forecast Chart
                st.subheader("Forecast Chart")
                st.plotly_chart(create_main_chart(df), use_container_width=True)
                
                st.divider()

                # Weather Advisory
                st.subheader("💡 Weather Advisory")
                for advice in generate_advisory(current):
                    st.info(advice)
else:
    st.info("Choose a city from the sidebar and click 'Get Forecast'.")