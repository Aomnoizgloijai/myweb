from fastapi import FastAPI


# models
import models
from database import engine
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

#static
from fastapi.staticfiles import StaticFiles
app.mount("/static", StaticFiles(directory="static"), name="static")

#templates
from fastapi.templating import Jinja2Templates
templates = Jinja2Templates(directory="templates")

# routers
from api import router
app.include_router(router)


# main page
from fastapi import Request
from fastapi.responses import HTMLResponse

#http://localhost:8000 recheck
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {
"request": request,
"message": "Hello World",
"score" : 76,
"activities":["swiming","Badminton","Tennis"]
})

#แสดงข้อมูลสินค้า
from database import SessionLocal
from models import Product , Category
from fastapi import FastAPI, Request, Form, UploadFile, File
from fastapi.responses import HTMLResponse, RedirectResponse
import shutil
import os


UPLOAD_DIR = "static/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.get("/products", response_class=HTMLResponse)
def products_list(request: Request):
    db = SessionLocal()
    try:
        products = db.query(Product).all()
        return templates.TemplateResponse("product_list.html", {
            "request": request,
            "products": products
        })
    finally:
        db.close()


#create products
@app.get("/products/create", response_class=HTMLResponse)
def create_form(request: Request):
    db = SessionLocal()
    try:
        categories = db.query(Category).all()
        return templates.TemplateResponse("product_form.html", {
            "request": request,
            "categories": categories
        })
    finally:
        db.close()


@app.post("/products/create")
def create_product(
    name: str = Form(...),
    price: float = Form(...),
    category_id: int = Form(...),
    image: UploadFile = File(None)
):
    db = SessionLocal()

    filename = None
    if image:
        filename = image.filename
        filepath = os.path.join(UPLOAD_DIR, filename)
        with open(filepath, "wb") as buffer:
            shutil.copyfileobj(image.file, buffer)

    product = Product(
        name=name,
        price=price,
        category_id=category_id,
        image=filename
    )

    db.add(product)
    db.commit()
    db.close()

    return RedirectResponse("/products", status_code=303)

#http://localhost:8000

@app.get('/api/hello')
def hello_api():
    return {'message': 'API Works!'}

#test เกรด 
@app.get('/api/grade')
def grade_api(score:float = None):
    if score >= 85:
        return {'grade': 'A'}
    elif score >= 75 and score < 85:
        return {'grade': 'B'}
    return {'grade': 'F'}