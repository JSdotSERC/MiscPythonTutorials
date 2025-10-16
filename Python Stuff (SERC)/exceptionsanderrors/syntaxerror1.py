#syntaxerror1.py

#demonstrating a syntax error in python

#create a var
customer_spend = 2000
discount = 0
price = 0

#suppose we give customers a discount of 10% if they spend £2000 or more
if customer_spend >= 2000:
    discount = 0.2
    price = customer_spend - (customer_spend * discount)
else:
    price = customer_spend
    
print (f'Price will be £{price}!') 