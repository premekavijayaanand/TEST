from Fastapi import FastAPI
app = FastAPI()
students = []
@app.get("/students")
def get_students():
    return students

@app.post("/students")
def add_student(student: dict):
    students.append(student)
    return "added"

@app.get("/students/{id}")
def get_student(id: int):
    for s in students:
        if s["id"] == id:
            return s
        return "not found"
    
@app.put("/students/{id}")
def update_student(id: int, student: dict):
    for i in range(len(students)):
        if students[i]["id"] == id:
            students[i] = student
            return "updated"
        return "not found"
    

@app.delete("/student/{id}")
def delete_student(id: int):
    for i in range(len(students)):
        if students[i]["id"] == id:
            students.pop(i)
            return "deleted"
        return "not found"