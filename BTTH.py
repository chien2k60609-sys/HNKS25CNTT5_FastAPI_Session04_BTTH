from fastapi import FastAPI

app = FastAPI()

courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]

@app.get("/courses")
def get_courses():
    return { "message": "Lấy danh sách khóa học thành công",
            "data": courses
            }
@app.get("/courses/search")
def get_courses_search(mode: str = None, category: str = None):
    lst = []
    for course in courses:
        search_courses = True
        if mode is not None:
            if course["mode"] != mode:
                search_courses = False
        if category is not None:
            if course["category"] != category:
                search_courses = False
        if search_courses == True:
            lst.append(course)
    return {
        "message": "Tìm kiếm khóa học thành công",
        "data": lst
    }

@app.get("/courses/{course_id}")
def get_course_detail(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return {
                "message": "Tìm thấy khóa học",
                "data": course
            }
    return {
        "message": "Không tìm thấy khóa học"
    }