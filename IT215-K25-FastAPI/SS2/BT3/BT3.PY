from fastapi import FastAPI

app = FastAPI()
students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]
@app.get("/students/active")
def lay_sinh_vien_dang_hoc():
    danh_sach_sinh_vien_dang_hoc = []

    for sinh_vien in students:
        if sinh_vien["status"] == "active":
            danh_sach_sinh_vien_dang_hoc.append(sinh_vien)

    if len(danh_sach_sinh_vien_dang_hoc) == 0:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }

    return {
        "message": "Danh sách sinh viên đang học",
        "data": danh_sach_sinh_vien_dang_hoc
    }