from typing import Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
# CORS
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Car API",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 開發用
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------
# Pydantic Models
# -------------------------
class CarCreate(BaseModel):
    brand: str
    year: int
    color: str

class CarUpdate(BaseModel):
    brand: str
    year: int
    color: str

class CarPatch(BaseModel):
    brand: Optional[str] = None
    year: Optional[int] = None
    color: Optional[str] = None

class Car(CarCreate):
    id: int

# -------------------------
# Fake Data
# -------------------------
cars: list[Car] = [
    Car(id=1, brand="Nissan", year=2020, color="red"),
    Car(id=2, brand="Toyota", year=2021, color="blue"),
    Car(id=3, brand="Honda", year=2019, color="black"),
    Car(id=4, brand="Ford", year=2022, color="white"),
    Car(id=5, brand="BMW", year=2023, color="gray"),
]

next_id = 6


# -------------------------
# Helper Function
# -------------------------
def find_car(car_id: int) -> Optional[Car]:
    for car in cars:
        if car.id == car_id:
            return car
    return None


# -------------------------
# Root
# -------------------------
@app.get("/")
def root():
    return {"message": "Welcome to Car API"}

# -------------------------
# Read
# -------------------------
@app.get("/cars", response_model=list[Car])
def get_cars():
    return cars

@app.get("/cars/{car_id}", response_model=Car)
def get_car(car_id: int):
    car = find_car(car_id)
    if not car:
        raise HTTPException(status_code=404, detail="Car not found")
    return car

# -------------------------
# Create
# -------------------------
@app.post("/cars", response_model=Car, status_code=201)
def create_car(data: CarCreate):
    global next_id
    new_car = Car(id=next_id, **data.model_dump())
    cars.append(new_car)
    next_id += 1
    return new_car

# -------------------------
# Update (PUT)
# -------------------------
@app.put("/cars/{car_id}", response_model=Car)
def update_car(car_id: int, data: CarUpdate):
    car = find_car(car_id)
    if not car:
        raise HTTPException(status_code=404, detail="Car not found")

    car.brand = data.brand
    car.year = data.year
    car.color = data.color
    return car

# -------------------------
# Partial Update (PATCH)
# -------------------------
@app.patch("/cars/{car_id}", response_model=Car)
def patch_car(car_id: int, data: CarPatch):
    car = find_car(car_id)
    if not car:
        raise HTTPException(status_code=404, detail="Car not found")

    if data.brand is not None:
        car.brand = data.brand
    if data.year is not None:
        car.year = data.year
    if data.color is not None:
        car.color = data.color

    return car

# -------------------------
# Delete
# -------------------------
@app.delete("/cars/{car_id}")
def delete_car(car_id: int):
    car = find_car(car_id)
    if not car:
        raise HTTPException(status_code=404, detail="Car not found")

    cars.remove(car)
    return {"message": "Car deleted successfully"}