emp = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

manv = emp["employee_id"]
ten = emp["full_name"]

emp["status"] = "official"
emp["base_salary"] = 15000000
del emp["department"]

print("Mã nhân viên:", manv)
print("Họ tên nhân viên:", ten)
print("Thông tin nhân viên sau xử lý:", emp)