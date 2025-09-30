from fastapi import FastAPI
 
app = FastAPI()

@app.get("/member")
def hello():
    return{"meta0l james"}

@app.get("/memberDetails")
def memberDetails():
    mock_data=[{ 
        "id":1,
        "name":"james",
        "email":"james2gmail.com"
    },{ "id":2,
        "name":"donld",
        "email":"donald2gmail.com",
        "phone":"1234567890"}]
    return mock_data
    