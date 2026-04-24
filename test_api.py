from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_hello():
    response = client.get("/api/hello")
    assert response.status_code == 200
    assert response.json() == {"message": "API Works!"}


#Test Happy case
def test_grade_A():
    res = client.get("/api/grade?score=90")
    assert res.status_code == 200
    assert res.json()["grade"] == "A"

#Test Eage case
def test_grade_low_score():
    res = client.get("/api/grade?score=0")
    assert res.status_code == 200
    assert res.json()["grade"] == "F"

#Test Boundary Case (ค่าตรงเส้นแบ่ง)
def test_grade_boundary_85():
    res = client.get("/api/grade?score=85")
    assert res.status_code == 200
    assert res.json()["grade"] == "A"
def test_grade_boundary_75():
    res = client.get("/api/grade?score=75")
    assert res.status_code == 200
    assert res.json()["grade"] == "B"

#Invalid Case (กรณีกรอกข้อมูลผิด)
def test_grade_invalid_type():
    res = client.get("/api/grade?score=abc")
    assert res.status_code == 422 # validation error from FastAPI


#https://github.com/Aomnoizgloijai/myweb.git 