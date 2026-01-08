# 2. (15 marks) Data Structures
   # The code for this question must be written in the provided file question_2.py. This file
   # contains two global dictionaries (LOCATIONS, RESTAURANTS). You should use the
   # global dictionaries as the data source for your solution. You should neither remove or edit
   # the dictionaries when you submit your solution.
   # Restaurants with ‘Michelin Stars’ are highly sought after and need to be booked well in
   # advance. The aim here is to write a python module that searches the dictionaries and
   # outputs the results in the required format.

LOCATIONS = {'Belgium': ['Zedelgem', 'Kontich', 'Roeselare'],
             'France': ['Valence', 'Paris'],
             'Italy': ['Florence', 'Milan']
                }

RESTAURANTS = {'Bar Bulot': ['Zedelgem', 1],
               'Enoteca Pinchiorri': ['Florence', 3],
               'Kei':['Paris', 3],
               'Fortuin': ['Kontich', 1 ],
               'Boury': ['Valence', 3],
               'La Voile': ['Valence', 2],
               'Contraste': ['Paris', 1],
               'Andrea Aprea':['Milan', 2],
               'Seta':['Milan', 2],
               'Boury B':['Roeselare', 3]}

# (i) [5 marks] Format string
         # Define a function format_details that formats the details of a restaurant. This
         # function should take a list containing the name of the restaurant, its location and the
         # number of Michelin stars as asterisks (*). It should return a string in the following
         # format, ending in a new line.
            # >>> format_details(['Bar Bulot', 'Zedelgem', 1])
            # Bar Bulot is located in Zedelgem and has * star.
            # >>> format_details(['Seta', 'Milan', 2])
            # Seta is located in Milan and has ** stars.

def format_details(details:list) -> str:
   if len(details) != 3:
      raise ValueError("Invalid details.")
   
   name, location, rating = details
   rating_str = ""
   if rating == 1:
      rating_str = "* star"
   else:
      rating_str = "*" * rating + " stars"
   return f"{name} is located in {location} and has {rating_str}.\n"

print(format_details(['Bar Bulot', 'Zedelgem', 1]))
print(format_details(['Seta', 'Milan', 2]))

# (ii) [10 marks] Find data
         # Define a function find_restaurants()that returns a formatted string (using your
         # format_details function) with the restaurants that match the given details. The
         # function should take two parameters: the name of the country and the number of
         # ‘Michelin Stars’. No restaurant has more than 3 stars and no restaurant in the
         # dictionary has less than 1 star. Your function should raise a value error if the number of
         # stars requested is out of these bounds, or if the country requested is not in the
         # dictionary.
            # >>> find_restaurants('Italy', 2)
            # Andrea Aprea is located in Milan and has ** stars.
            # Seta is located in Milan and has ** stars.
            # If there are no matches to the query you should return the following statement,
            # ending in a new line.:
            # >>> find_restaurants('Italy', 1)
            # There are no * star restaurants in Italy.

def find_restaurants(country:str, stars:int) -> str:
   if stars > 3 or stars < 1:
      raise ValueError("Invalid number of Michelin Stars.")
   
   if country not in LOCATIONS:
      raise ValueError("Given country is not in the dictionary.")
   
   res = ""
   cities = LOCATIONS[country]

   for city in cities:
      for name, (location, rating) in RESTAURANTS.items():
         if rating == stars and location == city:
            res += format_details([name, location, rating])

   if res == "":
      rating_str = ""
      if stars == 1:
         rating_str = "* star"
      else:
         rating_str = "*" * stars + " stars"
      return f"There are no {rating_str} restaurants in {country}.\n"
   else: 
      return res

print(find_restaurants("Italy", 2))
print(find_restaurants("Italy", 1))