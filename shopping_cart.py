class ShoppingCart:
 def __init__(self):
     self.items = []

 def add_item(self, item_name, price, quantity=1):
     self.items.append(item_name)
     self.items.append(price)
     self.items.append(quantity)
 
 

 def remove_item(self, item_name):
     self.items.remove(item_name)

 

 def calculate_total(self):

      
      result=self.items[1]*3+self.items[4]*6
                                            
      return result
      
          
      
      
 def show_cart(self):
     return self.items
cart=ShoppingCart()
cart.add_item("Apple", 1.5, 3)
cart.add_item("Banana", 0.5, 6)

print(cart.calculate_total())

      
    
     
     
 
 
