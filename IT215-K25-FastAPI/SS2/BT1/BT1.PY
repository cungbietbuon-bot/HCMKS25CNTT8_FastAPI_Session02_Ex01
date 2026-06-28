from fastapi import FastAPI
app = FastAPI()
students = ["An", "Binh", "Cuong"]
@app.get("/getStudents")
def getStudents():
    return "Danh sach sinh vien: " + str(students)


#Sua loi
from fastapi import FastAPI
app = FastAPI()
students = [
    {
        "id": 1,
        "name": "An",
        "id": 2,
        "name": "Binh",
        "id": 3,
        "name": "Cuong",
    }
]

@app.get("/students")
def getStudents() :
    return students