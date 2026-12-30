import pytest

from product_management.product import Product


def test_product_creation():
    product = Product("Laptop", 2000, 5, "Technology")
    
    assert product.name == "Laptop"
    assert product.price == 2000
    assert product.stock == 5
    assert product.category == "Technology"
    
def test_sell_product():
    product =Product("Laptop", 2000, 5, "Technology")
    
    product.sell(2)
    
    assert product.stock == 3

def test_sell_more_than_stock():
    product =Product("Laptop", 2000, 5, "Technology")
    
    with pytest.raises(ValueError):
        product.sell(10)

def test_restock_peoduct():
    product =Product("Laptop", 2000, 5, "Technology")
    
    product.restock(5)
    
    assert product.stock == 10
    
def test_invaild_discount():
    product =Product("Laptop", 2000, 5, "Technology")
    
    with pytest.raises(ValueError):
        product.apply_discount(60)
        
def test_apply_discount():
    product =Product("Laptop", 2000, 5, "Technology")
    
    new_price = product.apply_discount(10)
    
    assert new_price == 1800
    assert product.price == 2000

    
    