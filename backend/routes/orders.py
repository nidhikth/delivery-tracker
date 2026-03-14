from fastapi import APIRouter
import json

router = APIRouter()
with open("data/orders.json") as f:
    orders = json.load(f)
@router.get('/')
def index():
    return{'message':'hello world'}

@router.get('/orders')
def getAllOrders():
    return orders

@router.get('/orders/{orderId}')
def getOrderById(orderId:int):
    for order in orders:
        if orderId == order['id']:
            return order
    
    return {'error':'id not present'}

@router.get('/ordersByStatus')
def getOrderByStatus(orderStatus):
    sameStatusOrderList = []
    for order in orders:
        if order['status'] == orderStatus:
            sameStatusOrderList.routerpend(order)
    if(len(sameStatusOrderList)>0):
        return sameStatusOrderList
    else:
        return {'error':'this status order is not present'}

