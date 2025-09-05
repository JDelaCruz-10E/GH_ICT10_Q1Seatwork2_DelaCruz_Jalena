from pyscript import display


restaurant_name = 'Manhattan Cafe'  # String
owner_name = 'Owner: Jalena Dela Cruz'  # String
year_established = 'Since 2025'  # String
popular_item_price = 100  # Integer
has_delivery = True  # Boolean
product_names = ['Macchiato', 'Espresso', 'Cappucino']  # List
business_hours = 'Open: 8:00 AM - 9:00 PM'  # String
menu_prices = (150, 120, 170, 80, 100)  # Tuple
common_allergens = ['Milk', 'Soybeans', 'Wheat']  # List
tax_rate = 0.08  # float
price_list = 'Menu Pricelist'  # String

display(restaurant_name, target='div1')
display(owner_name, target='div1')
display(year_established, target='div1')
display(price_list, target='div2')
display(product_names, target='div2')
display(menu_prices, target='div2')
display(business_hours, target='div3')