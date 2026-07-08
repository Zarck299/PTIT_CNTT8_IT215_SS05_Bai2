#Chỉ ra lỗi thông qua testcase:
# Test case 1: Học viên SV001 đăng ký lại khóa học course_id = 1
# Dữ liệu gửi lên: {"student_id": "SV001","course_id": 1}
# Kết quả hiện tại
# API vẫn tạo thành công một bản ghi đăng ký mới mặc dù học viên SV001 đã đăng ký khóa học có course_id = 1.
# Kết quả đúng mong muốn
# API phải từ chối yêu cầu và trả về lỗi:
# {"detail": "Student already enrolled in this course"}
# Lỗi phát hiện
# API không kiểm tra xem học viên đã đăng ký khóa học này hay chưa trước khi thêm bản ghi mới, dẫn đến dữ 
# liệu đăng ký bị trùng.
# Test case 2: Học viên SV002 đăng ký lại khóa học course_id = 1
# Dữ liệu gửi lên
# {"student_id": "SV002","course_id": 1}
# Kết quả hiện tại
# API vẫn tạo thêm một bản ghi đăng ký mới cho học viên SV002 ở cùng khóa học.
# Kết quả đúng mong muốn
# API phải trả về lỗi:{"detail": "Student already enrolled in this course"}
# và không thêm bản ghi mới vào danh sách enrollments.
# Lỗi phát hiện
# Chương trình không kiểm tra sự kết hợp giữa student_id và course_id trước khi tạo đăng ký mới, 
# khiến một học viên có thể đăng ký cùng một khóa học nhiều lần
#Phần code:
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
app = FastAPI()
enrollments = [
    {
        "id": 1,
        "student_id": "SV001",
        "course_id": 1
    },
    {
        "id": 2,
        "student_id": "SV002",
        "course_id": 1
    }
]

class EnrollmentCreate(BaseModel):
    student_id: str
    course_id: int

@app.post("/enrollments", status_code=status.HTTP_201_CREATED)
def create_enrollment(enrollment: EnrollmentCreate):

    for item in enrollments:
        if (
            item["student_id"] == enrollment.student_id
            and item["course_id"] == enrollment.course_id
        ):
            raise HTTPException(
                status_code=400,
                detail="Student already enrolled in this course"
            )

    new_enrollment = {
        "id": len(enrollments) + 1,
        "student_id": enrollment.student_id,
        "course_id": enrollment.course_id
    }

    enrollments.append(new_enrollment)

    return {
        "message": "Enroll successfully",
        "data": new_enrollment
    }