from praktikum.database import Database

def test_available_buns():
    database = Database()
    buns = database.available_buns()
    
    assert isinstance(buns, list)
    assert len(buns) == 3

def test_available_ingredients():
    database = Database()
    ingredients = database.available_ingredients()
    
    assert isinstance(ingredients, list)
    assert len(ingredients) == 6