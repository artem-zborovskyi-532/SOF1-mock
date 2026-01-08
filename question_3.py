# 3. (30 marks) I/O
    # The code for this question must be written in the provided file question_3.py.
    # You will need to use the files: ‘Recipes.csv’, and ‘Ingredients.csv’ to answer this
    # question. When writing your functions you should assume no folder hierarchy.
    # The aim of this question is to define a module for calculating the cost of ingredients to
    # fulfil given orders for a bakery. The file ‘Ingredients.csv’ contains a list of ingredients
    # followed by their cost (£) and the weight in which they can be purchased. All weights are
    # in kilograms (kg), except for milk which is in litres (l), and eggs and lemons which are per
    # number of items in a box. For example:
    # ‘flour,1.56,1.50’ - flour can be purchased at £1.56 for 1.5kg.
    # ‘lemons,1.15,4.00’ – lemons can be purchased for £1.15 for a box of 4
    # The file ‘Recipes.csv’ gives the recipes for 4 types of muffins. Each line lists the item name,
    # the number of muffins the recipe produces, followed by each ingredient and the quantity
    # required. For example:
    # ‘chocolate,6,flour,0.125,…’ – Chocolate Muffin, makes 6 muffins, ingredient
    # ‘flour’ 0.125kg required for this recipe

# (i) [4 marks]
    # Define a function named import_files that takes two parameters for the,
    # ‘Ingredients.csv’ and ‘Recipes.csv’ files in that order. This function should raise a
    # FileNotFoundError if either of the files are not available.
    # This function should import the contents of the two files into two global dictionaries,
    # so this data is accessible to all the functions in this module. To avoid precision errors
    # with your calculations, convert all float values into relevant integer values before
    # adding to the dictionary. The structure of your dictionaries should be as follows:
        # Ingredient dictionary:
            # {'flour': (156, 1500), 'butter': (210, 250), …}
            # {'KEY': (VALUE, VALUE) … }
        # Recipe dictionary:
            # {'chocolate': (6, {'flour': 125, 'eggs': 1, …})}
            # {'KEY':(VALUE, {'KEY': VALUE, 'KEY': VALUE … })}
    # Define a second function export_data() that takes no parameters and returns the
    # contents of the global dictionaries as a list in the order: ingredients, recipes. For
    # example:
    # [{Ingredients},{Recipes}]
    # [{'flour': (156, 1500), ... 'lemons': (115, 4)}, {'chocolate':
    # (6, {'flour': 125, 'eggs': 1, 'sugar': 60, 'milk': 100,
    # 'yogurt': 140, 'cocoa': 25}), ... 'lemon': (6, {'flour': 115,
    # 'butter': 100, 'eggs': 2, 'sugar': 100, 'yogurt': 100, 'lemons':
    # 2}), 'oat': (9, {'butter': 20, 'eggs': 2, 'milk': 100, 'oats':
    # 200})}]
    # HINT: Careful check that your conversion is working correctly for all ingredients.
    # Mistakes here will result in errors (failed test) in the remining questions.

DIR = 'data/'

INGREDIENTS = {}
RECIPES = {}

COUNT_ITEMS = ["eggs", "lemons"]
LIQUID_ITEMS = ["milk"]

def import_files(ingredients_file:str, recipes_file:str) -> None:
    try:
        with open(DIR + ingredients_file, "r") as f1:
            for line in f1:
                line = line.strip("\n")
                name, cost, quantity = line.split(",")

                cost = int(round(float(cost) * 100))
                quantity = float(quantity)

                if name in COUNT_ITEMS:
                    quantity = int(quantity)
                elif name in LIQUID_ITEMS:
                    quantity = int(round(quantity * 1000))
                else:
                    quantity = int(round(quantity * 1000))
                    
                INGREDIENTS[name] = (cost, quantity)
    except:
        raise FileNotFoundError(f"File not found: {ingredients_file}")
    
    try:
        with open(DIR + recipes_file, "r") as f2:
            for line in f2:
                line = line.strip("\n")
                data = line.split(",")
                name, number_of_muffins, ingredients = data[0], data[1], data[2:]

                number_of_muffins = int(number_of_muffins)
                ingredients_dict = {}

                for i in range(0, len(ingredients), 2):
                    ingredient_name = ingredients[i]
                    ingredient_quantity = float(ingredients[i + 1])

                    if ingredient_name in COUNT_ITEMS:
                        ingredient_quantity = int(ingredient_quantity)
                    elif ingredient_name in LIQUID_ITEMS:
                        ingredient_quantity = int(round(ingredient_quantity * 1000))
                    else:
                        ingredient_quantity = int(round(ingredient_quantity * 1000))
                    ingredients_dict[ingredient_name] = ingredient_quantity
                RECIPES[name] = (number_of_muffins, ingredients_dict)
    except:
        raise FileNotFoundError(f"File not found: {recipes_file}")

# import_files("Ingredients.csv", "Recipes.csv")
# print(INGREDIENTS)
# print("\n")
# print(RECIPES)
# print("\n")

def export_data() -> list:
    return [INGREDIENTS, RECIPES]

# print(export_data())
# print("\n")

# (ii) [10 marks]
    # Define a function named total_ingredients() that takes a list of orders and
    # returns a dictionary of all the ingredients required to fulfill those orders. A
    # ValueError should be raised if the quantity ordered is zero or less, or the quantity
    # ordered is not a multiple of the recipes production quantity. A TypeError should be
    # raised if the list of orders is malformed, e.g. does not have a name followed by a
    # quantity.
        # ['chocolate', 48, 'blueberry', 12] – this is a well-formed, valid list of orders
        # ['oat', 16, 'chocolate', 11, 'lemon', 0] – these are all invalid orders
        # [48, 'chocolate', 'blueberry']- this is a malformed list of orders
            # >>> total_ingredients(['chocolate', 12])
            # {'flour': 250, 'eggs': 2, 'sugar': 120, 'milk': 200, 'yogurt':
            # 280, 'cocoa': 50}

def total_ingredients(orders:list) -> dict:
    total_ingredients_dict = {}
    for i in range(0, len(orders), 2):
        order = orders[i]
        quantity = orders[i + 1]

        if type(quantity) != int or order not in RECIPES:
            raise TypeError("The list of orders is malformed")
        
        production_quantity = RECIPES[order][0]

        if quantity <= 0 or quantity % production_quantity != 0:
            raise ValueError("Invalid order/orders.")
        
        factor = int(quantity / production_quantity)
        recipe_ingredients = RECIPES[order][1]

        for ingredient_name, ingredient_quantity in recipe_ingredients.items():
            total_ingredients_dict[ingredient_name] = ingredient_quantity * factor

    return total_ingredients_dict

# print(total_ingredients(['chocolate', 12]))
# print("\n")

# (iii) [8 marks] Calculate order cost
    # Define a function named total_cost() that takes, as a single parameter, the
    # dictionary output from total_ingredients()(Question 3ii, above). This function
    # should calculate the cost of all the ingredients and return a list containing the total
    # cost of all ingredients, followed by a dictionary listing each ingredient, the number of
    # packs required, and the total cost for those packs. Items can only be purchased in the
    # given pack quantity (size). If 2 eggs are required a pack of 10 must be purchased. Packs
    # cannot be divided into smaller portions.
    # For example, the output of this function should have the following structure:
        # [TOTAL COST, {'KEY':(PACK_QTY, TOTAL_PACK_COST)}]
            # >>> ing = {'flour': 250, 'eggs': 2, 'sugar': 120, 'milk': 200,
            # 'yogurt': 280, 'cocoa': 50}
            # >>> total_cost(ing)
            # [2204, {'flour': (1, 156), 'eggs': (1, 190), 'sugar': (1, 473),
            # 'milk': (1, 155), 'yogurt': (1, 240), 'cocoa': (1, 990)}]

def total_cost(ingredients_dict:dict) -> list:
    total_price = 0
    total_dict = {key: 0 for key in ingredients_dict}

    for ingredient_name, ingredient_quantity in ingredients_dict.items(): 
        pack_price = INGREDIENTS[ingredient_name][0]
        pack_quantity = INGREDIENTS[ingredient_name][1]

        packs_needed = (ingredient_quantity + pack_quantity - 1) // pack_quantity

        price = packs_needed * pack_price
        total_price += price

        total_dict[ingredient_name] = (packs_needed, price)
        
    return [total_price, total_dict]

# ing = {'flour': 250, 'eggs': 2, 'sugar': 120, 'milk': 200,'yogurt': 280, 'cocoa': 50}
# print(total_cost(ing))
# print("\n")

# (iv) [8 marks] Formatted output
    # Define a function named shopping_list(). This function should take three
    # parameters. Two strings for each of the files ‘Ingredients.csv’ and ‘Recipes.csv’
    # respectively, followed by a list that will contain the orders for the bakery. The list
    # containing the orders is structured as described above in Question 3ii. This function
    # should use all three of the functions you have so far defined (Question 3i-iii) to
    # generate a readable shopping list as follows:
        # >>> ing_file = 'Ingredients.csv'
        # >>> recipe_file = 'Recipes.csv'
        # >>> orders = ['chocolate', 96]
        # >>> print(shopping_list(ing_file, recipe_file, orders))
            # Ingredient    Qty     Cost
            # flour         2       £3.12
            # eggs          2       £3.80
            # sugar         1       £4.73
            # milk          1       £1.55
            # yogurt        3       £7.20
            # cocoa         1       £9.90
            # Total Cost:           £30.30
    # The output is in three columns. Each column is a fixed width: 12, 4, and 8 characters
    # respectively. The first column is left justified and the second and third columns are
    # right justified. All costs should be in displayed as pounds and pence (2 decimal places).
    # This table should end with a new line.

def shopping_list(ingredients_file:str, recipes_file:str, order:list) -> str:
    import_files(ingredients_file, recipes_file)

    ingredients_needed = total_ingredients(order)
    receipt = total_cost(ingredients_needed)
    total_price = receipt[0] / 100
    receipt_detailts = receipt[1]

    output = f"{'Ingredient':<12}{'Qty':>4}{'Cost':>8}\n"
    for ingredient, (quantity, cost) in receipt_detailts.items():
        cost = cost / 100
        output += f"{ingredient:<12}{quantity:>4}{'£'+format(cost, '.2f'):>8}\n"
    output += f"{'Total Cost:':<16}{'£'+format(total_price, '.2f'):>8}\n"
    return output

ing_file = 'Ingredients.csv'
recipe_file = 'Recipes.csv'
orders = ['chocolate', 96]
print(shopping_list(ing_file, recipe_file, orders))