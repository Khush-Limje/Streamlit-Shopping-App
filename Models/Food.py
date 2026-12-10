from dataclasses import dataclass 

@dataclass
class Food:
    FoodName:str = ""
    FoodDescription:str = ""
    FoodCategory:str = ""
    FoodPrice:float = 0.0
