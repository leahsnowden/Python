import math

def haversine_miles(lat1, lon1, lat2, lon2):
    # Radius of the Earth in miles
    EARTH_RADIUS_MILES = 3958.8

    # Convert latitude and longitude from degrees to radians
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])

    # Haversine formula differences
    dlat = lat2 - lat1
    dlon = lon2 - lon1

    # Apply formula
    a = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    c = 2 * math.asin(math.sqrt(a))

    return c * EARTH_RADIUS_MILES


# Example usage (New York to Los Angeles)
A_lat = float(input("Please input latitude for point A: "))
A_lon = float(input("Please input longitude for point A: "))
B_lat = float(input("Please input latitude for point B: "))
B_lon = float(input("Please input longitude for point B: "))

distance = haversine_miles(A_lat, A_lon, B_lat, B_lon)
print(f"Distance: {distance:.2f} miles")