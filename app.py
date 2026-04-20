from fastapi import FastAPI,Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
app = FastAPI()
templates = Jinja2Templates(directory="templates")
@app.get("/",response_class=HTMLResponse)
async def show(request:Request):
    return templates.TemplateResponse("main.html",
                                      {"message":"HELLO FROM FAST"},
                                      {"request":request})