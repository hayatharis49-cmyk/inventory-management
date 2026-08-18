# Inventory Management System
# This is the main file that runs the inventory management menu
# It imports from inventory, analysis and visualisation modules
# and provides a command line interface for managing products

from inventory import product, inventory
from analysis import (total_inventory_value,
                      average_price_by_category,
                      most_expensive_products,
                      low_stock_summary,
                      stock_value_by_category,
                      inventory_statistics)
from visualisation import (plot_stock_levels,
                           plot_stock_value_by_category,
                           plot_category_distribution,
                           plot_most_expensive)

# create the main inventory object
p = inventory()

# main menu loop runs until user chooses to exit
while True:
    print("1-Add a product")
    print("2-Remove a product")
    print("3-Update the quantity")
    print("4-Get a product")
    print("5-Get all products")
    print("6-Check low stock")
    print("7-Save to CSV")
    print("8-Load from CSV")
    print("9-Total inventory value")
    print("10-Average price by category")
    print("11-Most expensive products")
    print("12-Low stock summary")
    print("13-Stock value by category")
    print("14-Inventory statistics")
    print("15-Stock levels chart")
    print("16-Stock value by category chart")
    print("17-Category distribution chart")
    print("18-Most expensive products chart")
    print("19-Exit")

    choice = input("Enter your choice: ")

    # add a new product with full details from user input
    if choice == "1":
        try:
            product_id = int(input("Enter product_id: "))
            name = input("Enter product name: ")
            category = input("Enter category name: ")
            price = float(input("Enter price: "))
            quantity = int(input("Enter quantity: "))
            reorder_value = int(input("Enter reorder_value: "))
            x = product(product_id, name, category, price, quantity, reorder_value)
            p.add_product(x)
            print(f"{name} added successfully")
        except ValueError:
            print("Please enter a valid number")
            continue

    # remove a product by its ID
    elif choice == "2":
        product_id = int(input("Enter product_id: "))
        p.remove_product(product_id)
        print(f"Product {product_id} removed successfully")

    # update the quantity of an existing product
    elif choice == "3":
        product_id = int(input("Enter product_id: "))
        quantity = int(input("Enter new quantity: "))
        p.update_quantity(product_id, quantity)
        print(f"Quantity updated to {quantity} successfully")

    # search and display a single product by ID
    elif choice == "4":
        product_id = int(input("Enter product_id: "))
        result = p.get_product(product_id)
        if result:
            print(result)
        else:
            print("Product not found")

    # display all products in the inventory
    elif choice == "5":
        result = p.get_all_products()
        for x in result:
            print(x)

    # display products that are below their reorder level
    elif choice == "6":
        low = p.get_low_stock()
        if low:
            for item in low:
                print(item)
        else:
            print("All products are well stocked")

    # save current inventory to CSV file
    elif choice == "7":
        p.save_to_csv()
        print("Inventory saved successfully")

    # load inventory from CSV file
    elif choice == "8":
        p.load_from_csv()
        print("Inventory loaded successfully")

    # analysis options using pandas and numpy
    elif choice == "9":
        print(f"Total inventory value: {total_inventory_value(p)}")

    elif choice == "10":
        print(average_price_by_category(p))

    elif choice == "11":
        print(most_expensive_products(p))

    elif choice == "12":
        print(low_stock_summary(p))

    elif choice == "13":
        print(stock_value_by_category(p))

    elif choice == "14":
        print(inventory_statistics(p))

    # chart options using matplotlib
    elif choice == "15":
        plot_stock_levels(p)

    elif choice == "16":
        plot_stock_value_by_category(p)

    elif choice == "17":
        plot_category_distribution(p)

    elif choice == "18":
        plot_most_expensive(p)

    # exit the program
    elif choice == "19":
        print("Exited successfully")
        break
