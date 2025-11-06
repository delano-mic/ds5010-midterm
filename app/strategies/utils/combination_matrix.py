class CombinationMatrix:
    """
    Generates a matrix of all possible combinations for three variables.
    
    This class creates combinations where each variable can take on values
    from 0 to a specified maximum value (inclusive). 0 is important here since 
    we can have have cases where we want to test the efficiency of scenarios 
    where we make 0 batches of a given blend.
    
    Attributes:
        max_value1 (int): Maximum value for the first variable
        max_value2 (int): Maximum value for the second variable
        max_value3 (int): Maximum value for the third variable
    """
    
    def __init__(self, max_value1: int, max_value2: int, max_value3: int):
        """
        Initialize the CombinationMatrix with maximum values for each variable.
        
        Args:
            max_value1 (int): Maximum value for variable 1 (range: 0 to max_value1)
            max_value2 (int): Maximum value for variable 2 (range: 0 to max_value2)
            max_value3 (int): Maximum value for variable 3 (range: 0 to max_value3)
        
        Raises:
            ValueError: If any max_value is negative
        """
        if max_value1 < 0 or max_value2 < 0 or max_value3 < 0:
            raise ValueError("Maximum values must be non-negative")
        
        self.max_value1 = max_value1
        self.max_value2 = max_value2
        self.max_value3 = max_value3
    
    def generate_combinations_generator(self):
        """
        Generate combinations using a genertopr for memory purposes. 
        This is important since it's possible that we could have combination cardinality
        in the billions for cases where the current resource inventory can support 1K batches or more for each blend.
        
        Yields:
            tuple: Each combination as (var1, var2, var3)
        """
        for var1 in range(self.max_value1 + 1):
            for var2 in range(self.max_value2 + 1):
                for var3 in range(self.max_value3 + 1):
                    yield (var1, var2, var3)
    
    def get_total_combinations(self):
        """
        Calculate the total number of combinations without generating them.
        
        Returns:
            int: Total number of possible combinations
        """
        ## +1 is important here since we want to include the case where we make 0 batches of a given blend
        return (self.max_value1 + 1) * (self.max_value2 + 1) * (self.max_value3 + 1)
    
    def __str__(self):
        total = self.get_total_combinations()
        return (f"CombinationMatrix(max_values=({self.max_value1}, {self.max_value2}, "
                f"{self.max_value3}), total_combinations={total:,})") # "," Is a pythonic way of ensuring that large numbers are format5ted with commas
