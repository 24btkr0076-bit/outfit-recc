# Outfit Recommender (Rule-Based)

def recommend_outfit(temperature, weather):
    if weather.lower() in ['rainy', 'stormy']:
        return "☔ It's wet outside! Wear a waterproof jacket and boots."
    elif weather.lower() in ['snowy', 'cold']:
        return "❄️ It's cold! Wear a warm coat, gloves, and a scarf."
    elif temperature > 30:
        return "☀️ It's hot! Wear shorts, a t-shirt, and sunglasses."
    elif 20 <= temperature <= 30:
        return "🌤️ Warm day! Light shirt and jeans would be perfect."
    elif 10 <= temperature < 20:
        return "🌦️ Mild weather. Try a light jacket or hoodie."
    else:
        return "🥶 It's quite cold. Wear a sweater, jacket, and warm pants."

# Example usage:
temp = float(input("Enter temperature (°C): "))
weather = input("Enter weather (sunny, rainy, cold, etc.): ")
print(recommend_outfit(temp, weather))
