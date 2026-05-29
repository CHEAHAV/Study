
from fastapi import FastAPI, status
from fastapi.responses import HTMLResponse, JSONResponse

from item import Item

app = FastAPI()

@app.post('/items/')
def create_item(item: Item):
    #Request bodies with Pydantic models.
    item_dict = item.dict()
    if item.tax : 
        total_price = item.price + item.tax
        item_dict.update({'total_price' : total_price})
    return item_dict
    
@app.get('/json-example/')
async def json_example():
    content = {"message" : "This is an example of JSON response", "data" : [1,2,3,4,5]}
    headers = {"X-Custom-Header": "My custom header value"}
    return JSONResponse(content=content, headers=headers, status_code=status.HTTP_200_CREATED)

@app.get('/html-example/')
async def html_example():
    httml_content = """ 
    <html>
        <head><title>FastAPI HTML</title></head>
        <body><h1>Hello from FastAPI!</h1><p>This is HTML.</p></body>
    </html>
    """
    return HTMLResponse(content=httml_content, status_code=status.HTTP_200_OK)
    
from fastapi.templating import Jinja2Templates
from fastapi import Request

@app.get('/template-example/', response_class=HTMLResponse)
async def template_example(request: Request):
    context = {"request": request, "message": "Hello from FastAPI with Jinja2!"}
    templates = Jinja2Templates(directory="templates")
    return templates.TemplateResponse("index.html", context)


import numpy as np

arr_1d = np.array([1, 2, 3, 4, 5])
print("The arr-1d is : ", arr_1d)

matrix = np.array([[1, 2], [3, 4]])
print("The matrix is : ", matrix)

tensor = np.zeros((2, 2, 2))
print("The tensor is : ", tensor)