from fastapi import FastAPI,Form
from pydantic import BaseModel,Field,HttpUrl
from typing import List, Set
from uuid import UUID
from datetime import date, datetime , time , timedelta

app = FastAPI()

class Profile(BaseModel):
    name: str
    age: int
    email: str

class Image(BaseModel):
    name: str
    image: HttpUrl

class Product(BaseModel):
    name: str = Field(..., example="iphone")
    price: int = Field(gt=0, description="Price must be greater than zero")
    discount: int = Field(default=0,examples=[10])
    price_discount: int
    tags: List[str] = []
    new_tags: Set[str] = set()
    images: List[Image] = []

    model_config = {
         "json_schema_extra": {  
            "example": { 
                
                "name": "Product 1",
                "price": 100,
                "discount": 10,
                "price_discount": 90,
                "tags": ["tag1", "tag2"],
                "new_tags": ["new_tag1", "new_tag2"],
                "images": [
                    {
                        "name": "Image 1",
                        "image": "https://example.com/image1.jpg"
                    },
                    {
                        "name": "Image 2",
                        "image": "https://example.com/image2.jpg"
                    }
                ]
            }
            
         }
    }


class Offer(BaseModel):
    name: str
    description: str
    price: int
    products: List[Product] 

class User(BaseModel):
    username: str
    email: str
    password: str

class Event(BaseModel):
    event_id: UUID
    start_date: date
    start_time: datetime
    duration: timedelta

@app.post('/login')
def login(user: str=Form(...), password: str=Form(...)):
    return {"user": user, "message": "Login successful!"}

@app.post('/addevent')
def add_event(event: Event):
    return {"event": event, "message": "Event added successfully!"}


@app.post('/addoffer')
def create_offer(offer: Offer):
    return {"offer": offer, "message": "Offer created successfully!"}

@app.post('/purchase')
def purchase(user: User, product: Product):
    return {"user": user, "product": product, "message": "Purchase successful!"}

@app.post('/addproduct/{product_id}')
def add_product(product_id: int, product: Product , category: str = None):
    product.price_discount = product.price - (product.price * product.discount / 100)
    return {"product_id": product_id, "product": product, "category": category, "price_after_discount": product.price_discount}
    


@app.post('/adduser')
def add_user(profile: Profile):
    return profile


@app.get('/profile/{userid}/comments/')
def profile_comments(userid: str,commentid: int):
    return {f"Comments for user {userid} and comment ID {commentid} retrieved successfully."}

@app.get('/product')
def product(id:int=None,price:float=None):
    return {f"The product has {id} and  price {price}"}

@app.get('/')
def index():
    return "Hello, World!"

@app.get('/property/admin')
def admin():
    return "This is the admin endpoint."

@app.get('/property/{id}')
def property(id: int):
    return {f"This is the property endpoint for property with ID {id}"}

@app.get('/movies')
def movies():
    return {"movies": ["Inception","The Matrix","Interstellar"]}