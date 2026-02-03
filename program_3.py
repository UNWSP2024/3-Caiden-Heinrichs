#Week 3, Program 3 - Shipping Charges
#Caiden Heinrichs
#02/06/26


def weight_conversion(weight):
    shippingCost = 0.0
    # Calculate the shipping charge.
    if weight <= 2:
        shippingCost = weight * 1.5
    elif weight <= 6:
        shippingCost = weight * 3
    elif weight <= 10:
        shippingCost = weight * 4
    else:
        shippingCost = weight * 4.75

    return shippingCost


if __name__ == '__main__':
    # Local variables
    weight = 0.0
    shippingCost = 0.0
    # Get package weight from the user.
    weight = float(input('Enter the weight of the package: '))
    # Display the shipping charge.
    shippingCost = weight_conversion(weight)
    print('Shipping charge: $', format(shippingCost, '.2f'))
