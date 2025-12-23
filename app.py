def food_guide(place):
    data = {
        "benachity": "Benachity is famous for egg rolls, chicken rolls, chowmein, and momos.",
        "city centre": "City Centre is great for chaat, coffee, sandwiches, and evening snacks.",
        "junction mall": "Near Junction Mall you’ll find burgers, fries, and fusion street food."
    }

    return data.get(place.lower(), 
        "Try local favorites like egg roll, phuchka, chowmein, or momos in busy market areas.")

while True:
    area = input("Enter a place or craving in Durgapur: ")
    print(food_guide(area))
