# Write code below 💖

class Restaurant:
  name= ""
  category= ""
  rating= 0.0
  delivery= False

  

bobs_burgers = Restaurant()
bobs_burgers.name = 'Bob\'s Burgers'
bobs_burgers.category = 'American Diner'
bobs_burgers.rating= 4.7
bobs_burgers.delivery= False


print(vars(bobs_burgers))

max_hotdogs = Restaurant()
max_hotdogs.name = 'Max Hotdogs'
max_hotdogs.category = 'Chilean Dinner'
max_hotdogs.rating= 4.0
max_hotdogs.delivery= True

print(vars(max_hotdogs))

lili_grill = Restaurant()
lili_grill.name = 'Lili Grill and Steak House'
lili_grill.category = 'American Diner'
lili_grill.rating= 7.0
lili_grill.delivery= True

print(vars(lili_grill))