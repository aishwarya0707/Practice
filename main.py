from fastapi import FastAPI, HTTPException, UploadFile, File
from pydantic import BaseModel, EmailStr, Field
app = FastAPI()
class Employee(BaseModel):
    name: str
    email: EmailStr
    phone:  str=Field(pattern =r'^\+?\d{10,15}$')
    age: int = Field(ge = 18, le=60)
    salary: float = Field(gt=0, le=100000)
employees = []
@app.post("/employees")
def create_employee(employee: Employee):
    employees.append(employee)
    return employee

@app.get("/employees/get")
def get_employee():
    return employees

@app.post("/upload-pdf")
async def upload_file(file:UploadFile = File(...)):
    contents =  await file.read()
    file_Size = len(contents)
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Invalid file type. Only PDF files are allowed.")
    elif file_Size > 5*1024:
        raise HTTPException(status_code=400, detail="File size exceeds the limit of 5) MB.")
    else:
        return {"filename": file.filename, "content_type": file.content_type, "size": file_Size}
    