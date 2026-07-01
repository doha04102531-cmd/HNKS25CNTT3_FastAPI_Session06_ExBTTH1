from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional


app = FastAPI()


courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]


class Course(BaseModel):
    code:str
    name:str = Field(min_length=1)
    duration:int = Field(gt=0)
    fee:float = Field(ge=0)



@app.get("/courses")
def get_courses(
    keyword:Optional[str]=None,
    min_fee:Optional[float]=None,
    max_fee:Optional[float]=None
):

    result=courses


    if keyword:
        result=[
            c for c in result
            if keyword.lower() in c["name"].lower()
            or keyword.lower() in c["code"].lower()
        ]


    if min_fee is not None:
        result=[
            c for c in result
            if c["fee"] >= min_fee
        ]


    if max_fee is not None:
        result=[
            c for c in result
            if c["fee"] <= max_fee
        ]


    return result




@app.get("/courses/{course_id}")
def get_course(course_id:int):

    for c in courses:
        if c["id"] == course_id:
            return c

    raise HTTPException(404,"Course not found")




@app.post("/courses")
def create_course(course:Course):

    for c in courses:
        if c["code"] == course.code:
            raise HTTPException(400,"Code already exists")


    new_course={
        "id":len(courses)+1,
        **course.dict()
    }


    courses.append(new_course)

    return new_course




@app.put("/courses/{course_id}")
def update_course(course_id:int,course:Course):

    for c in courses:

        if c["id"] == course_id:

            c.update(course.dict())

            return c


    raise HTTPException(404,"Course not found")




@app.delete("/courses/{course_id}")
def delete_course(course_id:int):

    for c in courses:

        if c["id"]==course_id:

            courses.remove(c)

            return {
                "message":"Deleted"
            }


    raise HTTPException(404,"Course not found")