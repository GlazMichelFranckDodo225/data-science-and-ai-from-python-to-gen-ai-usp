a = "Hello World"

print(a) # a

print(type(a)) # <class 'str'>

my_age = 25

print(my_age) # 25

print(type(my_age)) # <class 'int'>

score = 89.4

print(score) # 89.4

print(type(score)) # <class 'float'>

b = "10.5"

print(b) # 10.5

print(type(b)) # <class 'str'>

is_active = True

print(is_active) # True

print(type(is_active)) # <class 'bool'>

unit_price = 27
number_of_articles = 8
discount = 0.10
total_price = (unit_price * number_of_articles) - (unit_price * 8 * discount)
print(total_price) # 194.4

def calculate_total_price(number_of_articles):
    unit_price = 27
    discount = 0.10
    total_price = (unit_price * number_of_articles) - (unit_price * 8 * discount)

    return total_price

print(calculate_total_price(8))


