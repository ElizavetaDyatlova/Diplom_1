import pytest
from unittest.mock import Mock
from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE

class TestBurger:
    def test_set_buns(self):
        burger = Burger()
        bun = Bun("Тестовая булка", 100)
        burger.set_buns(bun)
        assert burger.bun == bun

    def test_add_ingredient(self):
        burger = Burger()
        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, "Тестовый соус", 50)
        burger.add_ingredient(ingredient)
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == ingredient

    def test_remove_ingredient(self):
        burger = Burger()
        ingredient1 = Ingredient(INGREDIENT_TYPE_SAUCE, "Соус 1", 50)
        ingredient2 = Ingredient(INGREDIENT_TYPE_SAUCE, "Соус 2", 60)
        burger.add_ingredient(ingredient1)
        burger.add_ingredient(ingredient2)
        
        burger.remove_ingredient(0)
        
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == ingredient2

    def test_move_ingredient(self):
        burger = Burger()
        ingredient1 = Ingredient(INGREDIENT_TYPE_SAUCE, "Соус 1", 50)
        ingredient2 = Ingredient(INGREDIENT_TYPE_SAUCE, "Соус 2", 60)
        burger.add_ingredient(ingredient1)
        burger.add_ingredient(ingredient2)
        
        burger.move_ingredient(0, 1)
        
        assert burger.ingredients[0] == ingredient2
        assert burger.ingredients[1] == ingredient1

    def test_get_price_with_mock(self):
        mock_bun = Mock()
        mock_bun.get_price.return_value = 100
        
        mock_ingredient = Mock()
        mock_ingredient.get_price.return_value = 50

        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        burger.add_ingredient(mock_ingredient)
        
        assert burger.get_price() == 300

    def test_get_receipt_with_mock(self):
        mock_bun = Mock()
        mock_bun.get_name.return_value = "Краторная булка"
        mock_bun.get_price.return_value = 100
        
        mock_ingredient = Mock()
        mock_ingredient.get_name.return_value = "Мясо"
        mock_ingredient.get_type.return_value = "FILLING"
        mock_ingredient.get_price.return_value = 300

        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        
        receipt = burger.get_receipt()
        
        assert "(==== Краторная булка ====)" in receipt
        assert "= filling Мясо =" in receipt
        assert "Price: 500" in receipt