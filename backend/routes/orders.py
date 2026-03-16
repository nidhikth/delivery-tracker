from fastapi import APIRouter
import json
from pydantic import BaseModel

router = APIRouter()

with open("data/orders.json") as f:
    orders = json.load(f)

class Order(BaseModel):
    id:int
    customer_name:str
    status:str
    address:str
    total_amountt:float
    latitude:float
    longitude:float

class UpdateOrder(BaseModel):
    id:int = None
    customer_name:str =None
    status:str =None
    address:str=None
    total_amount:float=None
    latitude:float=None
    longitude:float=None
    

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
    
    return {'error':'Order of this orderId is not present'}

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

@router.post('/createOrder')
def createOrder(order:Order):
    for item in orders:
        if item['id'] == order.id:
           return {'error':'order of this id is already present'}
    orders.append(order.dict())
    return order

@router.put('/updateOrder')
def updateOrder(order:UpdateOrder):
    for item in orders:
        if item['id'] == order.id:
            item['customer_name'] = order.customer_name
            item['status']= order.status
            item['address']= order.address
            item['total_amount']= order.total_amount
            item['latitude']= order.latitude
            item['longitude'] = order.longitude
            return item
    return {'error':'order of this id is not  present'}

@router.delete('/deleteOrder')
def deleteOrder(orderId:int):
    for order in orders:
        if order['id']==orderId:
            orders.remove(order)
            return order
    return {'error':'order of this id is not  present'}

    








