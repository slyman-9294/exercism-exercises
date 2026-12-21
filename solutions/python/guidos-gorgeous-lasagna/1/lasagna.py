"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""


#TODO (student): define your EXPECTED_BAKE_TIME (required) and PREPARATION_TIME (optional) constants below.
EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 2


print(EXPECTED_BAKE_TIME)
#TODO (student): Remove 'pass' and complete the 'bake_time_remaining()' function below.
def bake_time_remaining( elapsed_bake_time):
    """
    Function that takes the actual minutes the lasagna has been in the oven as
    an argument and returns how many minutes the lasagna still needs to bake
    based on the `EXPECTED_BAKE_TIME`.
    """

    remaining_time = EXPECTED_BAKE_TIME - elapsed_bake_time 
    return  remaining_time


#TODO (student): Define the 'preparation_time_in_minutes()' function below.
# To avoid the use of magic numbers (see: https://en.wikipedia.org/wiki/Magic_number_(programming)), you should define a PREPARATION_TIME constant.

# You can do that on the line below the 'EXPECTED_BAKE_TIME' constant.
# This will make it easier to do calculations and make changes to your code.
def preparation_time_in_minutes(number_of_layers):
    """Calculate the preparation time.
        Parameters:
        number_of_layers (int): The number of layers in the lasagna.
        Returns:
        int: The total time required  (in minutes) for preparing 
        This function takes an integer representing the number of lasagna 
        layers and the preparation time for the lasagna. It calculates 
        the total preparation time for cooking 
    """
    lasagna_time = PREPARATION_TIME * number_of_layers
    return lasagna_time
    
    


#TODO (student): define the 'elapsed_time_in_minutes()' function below.
def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate the elapsed cooking time.
        Parameters:
        number_of_layers (int): The number of layers in the lasagna.
        elapsed_bake_time (int): Time the lasagna has been baking in the oven.
        Returns:
        int: The total time elapsed (in minutes) preparing and baking.
        This function takes two integers representing the number of lasagna 
        layers and the time already spent baking the lasagna. It calculates 
        the total elapsed minutes spent cooking (preparing + baking).
    """
    lasagna_time = PREPARATION_TIME * number_of_layers
    total_Kitchen_time =  lasagna_time + elapsed_bake_time
    return total_Kitchen_time
    


# TODO (student): Remember to go back and add docstrings to all your functions
#  (you can copy and then alter the one from bake_time_remaining.)
