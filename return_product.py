def check_return(days):
    if days <= 7 and days >= 0:
        return "Eligible"
    else:
        return "Not Eligible"


if __name__ == "__main__":
    name = input("Enter customer name: ")
    product = input("Enter product name: ")
    days = int(input("Enter days since delivery: "))

    result = check_return(days)

    print("Customer:", name)
    print("Product:", product)
    print("Return Status:", result)