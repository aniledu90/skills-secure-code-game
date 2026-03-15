'''
Welcome to Secure Code Game Season-1/Level-1!

Follow the instructions below to get started:

1. tests.py is passing but code.py is vulnerable
2. Review the code. Can you spot the bug?
3. Fix the code but ensure that tests.py passes
4. Run hack.py and if passing then CONGRATS!
5. If stuck then read the hint
6. Compare your solution with solution.py
'''

from collections import namedtuple

MAX_AMOUNT = 1e6
MAX_AMOUNT_LIMIT = 1e18
Order = namedtuple('Order', 'id, items')
Item = namedtuple('Item', 'type, description, amount, quantity')

def validorder(order: Order):
    net = 0.0
    payable = 0.0
    for item in order.items:
        if item.type == 'payment':
            if abs(item.amount) < MAX_AMOUNT_LIMIT:
                net += round(item.amount,0)
        elif item.type == 'product':
            payable -= round(item.amount,0) * round(item.quantity,0)
        else:
            return "Invalid item type: %s" % item.type
    
    if abs(payable) > MAX_AMOUNT:
       return 'Total amount payable for an order exceeded'
    if (net + payable) != 0 or (net + payable) != 0.0:
        return "Order ID: %s - Payment imbalance: $%0.2f" % (order.id, net + payable)
    else:
        return "Order ID: %s - Full payment received!" % order.id