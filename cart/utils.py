"""Utility functions for the cart application."""

def calculate_cart_total(cart, movies_in_cart):
    """Calculate the total price of items in the cart.
    
    Args:
        cart (dict): Dictionary mapping movie IDs to quantities
        movies_in_cart (QuerySet): Movie objects in the cart
        
    Returns:
        int: Total price of all items in the cart
    """
    total = 0
    for movie in movies_in_cart:
        quantity = cart[str(movie.id)]
        total += movie.price * int(quantity)
    return total