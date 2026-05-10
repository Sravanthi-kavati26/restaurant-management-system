from abc import ABC,abstractmethod
class Customer:
  def __init__(self,name,mobile_num):
    self.name=name
    self.mobile_num=mobile_num
class Restaurant:
  def __init__(self,restaurant_name,menu):
    self.restaurnt_name=restaurant_name
    self.menu=menu
  def show_menu(self):
    print(self.menu)
class Cart():
  def __init__(self,customer,restaurant):
    self.customer=customer
    self.restaurant=restaurant
    self.items=[]
  def add_items(self,new_items):
    self.items.append(new_items)
  def calculate_items(self):
    return sum([val for obj in self.items for val in obj.values()])
  def Order_summary(self):
    print(f"Total bill:{self.calculate_items()}")
class Payment(ABC):
  @abstractmethod
  def pay():
    pass
class phonepay(Payment):
  def pay(self,money):
    print(f"{money} has been paid using phonepay")
class paytm(Payment):
  def pay(self,money):
    print(f"{money} has been paid using paytm")
class GooglePay(Payment):
  def pay(self,money):
    print(f"{money} has been paid using Googlepay")
class Fampay(Payment):
  def pay(self,money):
    print(f"{money} has been paid using Fampay")
print("Hello Sir/Madam welcome to the restaurent")
name=input("Please enter your Name")
mobile_number=input("enter you mobile_number")
customer=Customer(name,mobile_number)
print("1.Creamstone\n2.kfc\n3.village ruchulu\n4.modern_cooking")
selected_name=input("Please choose restaurant name")
match(selected_name):
  case "1":
    restaurant=Restaurant("1.Creamstone",{"1.sithaphal":399,"2.choco":677,"3.sapota":778})
    restaurant.show_menu()
    cart=Cart(restaurant,customer)
    while(True):
      items=input("please choose item 1or 2 or 3")
      match(items):
        case "1":
          cart.add_items({"1.sithaphal":399})
        case "2":
          cart.add_items({"2.choco":677})
        case "3":
          cart.add_items({"3.sapota":778})
        case __:
          print("please select in the menu only")
      if(items=="done"):
        break
    cart.Order_summary()
    amount=cart.calculate_items()
    payment_option=input("choosethe payment mode")
    match(payment_option):
      case "1":
        payment=phonepay()
        payment.pay(amount)
      case "2":
        payment=paytm()
        payment.pay(amount)
      case "3":
        payment=GooglePay()
        payment.pay(amount)
      case "4":
        payment=Fampay()
        payment.pay(amount)
  case "2":
    restaurant=Restaurant("2.KFC",{"1.wings":399,"2.legpiece":677,"3.french fries":778})
    restaurant.show_menu()
    cart=Cart(restaurant,customer)
    while(True):
      items=input("please choose item 1or 2 or 3")
      match(items):
        case "1":
          cart.add_items({"1.wings":399})
        case "2":
          cart.add_items({"2.choco":677})
        case "3":
          cart.add_items({"3.french fries":778})
        case __:
          print("please select in the menu only")
      if(items=="done"):
        break
    cart.Order_summary()
    amount=cart.calculate_items()
    payment_option=input("choose the payment mode")
    match(payment_option):
      case "1":
        payment=phonepay()
        payment.pay(amount)
      case "2":
        payment=paytm()
        payment.pay(amount)
      case "3":
        payment=GooglePay()
        payment.pay(amount)
      case "4":
        payment=Fampay()
        payment.pay(amount)      
  case "3":
    restaurant=Restaurant("3.village vantalu",{"1.Natu Kodi":399,"2.chicken with bhagara":677,"3.Dal":778})
    restaurant.show_menu()
    cart=Cart(restaurant,customer)
    while(True):
      items=input("please choose item 1or 2 or 3")
      match(items):
        case "1":
          cart.add_items({"1.Natu Kodi":399})
        case "2":
          cart.add_items({"2.chicken with bhagara":677})
        case "3":
          cart.add_items({"3.Dal":778})
        case __:
          print("please select in the menu only")
      if(items=="done"):
        break
    cart.Order_summary()
    amount=cart.calculate_items()
    payment_option=input("choose the payment mode")
    match(payment_option):
      case "1":
        payment=phonepay()
        payment.pay(amount)
      case "2":
        payment=paytm()
        payment.pay(amount)
      case "3":
        payment=GooglePay()
        payment.pay(amount)
      case "4":
        payment=Fampay()
        payment.pay(amount)      
  case "4":
    restaurant=Restaurant("3.modern cooking",{"1.French fries":399,"2.Potato Roll":677,"3.Chinese noodles":778})
    restaurant.show_menu()
    cart=Cart(restaurant,customer)
    while(True):
      items=input("please choose item 1or 2 or 3")
      match(items):
        case "1":
          cart.add_items({"1.French fries":399})
        case "2":
          cart.add_items({"2.Potato Roll":677})
        case "3":
          cart.add_items({"3.Chinese noodles":778})
        case __:
          print("please select in the menu only")
      if(items=="done"):
        break
    cart.Order_summary()
    amount=cart.calculate_items()
    payment_option=input("choose the payment mode")
    match(payment_option):
      case "1":
        payment=phonepay()
        payment.pay(amount)
      case "2":
        payment=paytm()
        payment.pay(amount)
      case "3":
        payment=GooglePay()
        payment.pay(amount)
      case "4":
        payment=Fampay()
        payment.pay(amount)      