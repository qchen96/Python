# define a function to calculate revenue for each product
# it takes a list of rows (dictionaries) as input and returns a dictionary 
# # with product names as keys and their corresponding revenue as values
def calculate_product_revenue(rows):
    return {
        row["product"]: float(row["price"]) * int(row["quantity"])
        for row in rows
    }

# define a function to calculate total revenue for each category
# it takes a list of rows (dictionaries) as input and returns a dictionary 
# # with category names as keys and their corresponding total revenue as values
def calculate_category_revenue(rows):
    category_totals = {}

    for row in rows:
        category = row["category"]
        revenue = float(row["price"]) * int(row["quantity"])
        category_totals[category] = (
# get() is a dictionary method that returns the value for a given key, 
# # or a default value 0 if the key is not found
            category_totals.get(category, 0) + revenue
        )

    return category_totals

# define a function to format currency values
# {amount:,.2f } , for thousand separter, .2 leave two decimial digits
# fixed-point decimial format

def format_currency(amount, symbol="$"):
    return f"{symbol}{amount:,.2f}"