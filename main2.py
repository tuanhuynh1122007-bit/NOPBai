class Student :
    def __int__(self,id,name,theory_score ,practice_score,project_score):
        self.__id = id 
        self.__name = name
        self.__theory_score = theory_score 
        self.__practice_score = practice_score
        self.__project_score = project_score 
        self.__final_score = 0
    def calculate_final_score ( self):
        self.__final_score = (self.__theory_score * 0.2) + (self.__practice_score * 0.3) + (
            self.__project_score * 0.5)
        
    def classsify_academic_rank ( self ):
        if self.__final_score < 5:
            self.__academic_rank = "Yếu"
        elif self.__final_score < 7:
            self.__academic_rank = "Trung bình"
        elif self.__final_score < 8.5 :
            s
        
class Student:
    def __init__(self, id, name, theory_score, practice_score, project_score):
        self.id = id
        self.name = name
        self.theory_score = theory_score
        self.practice_score = practice_score
        self.project_score = project_score
        self.final_score  = 0
        self.academic_rank = "Chưa cập nhật"


    def calculate_final_score(self):
        self.final_score = (self.theory_score * 0.2) + (self.practice_score* 0.3) + (self.project_score  * 0.5)
        return self.final_score

    def classify_academic_rank(self):
        if self.final_score > 10 or self.final_score < 0:
            print("Điểm không hợp lệ")

        if self.final_score < 5.0:
            self.academic_rank = "Yếu"
        elif self.final_score < 7.0:
            self.academic_rank = "Trung bình"
        elif self.final_score < 8.5:
            self.academic_rank = "Khá"
        else:
            self.academic_rank = "Giỏi"



class StudentManager:
    def __init__(self):
        self.students: list[Student] = []

    def show_student(self):
        if not self.students:
            print("Danh sách rỗng!")
            return

        print(f"{'Mã SV':<6}| {'Họ Tên':<20}| {'Điểm lý thuyết':<15}| {'Điểm thực hành':<15}| {'Điểm đồ án':<10}| {'Điểm tổng kết':<15}| {'Học lực':<15}")
        for i, v in enumerate(self.stores):
            print(f"{v.id:<6}| {v.name:<20}| {v.theory_score :<15}| {v.practice_score :<15}| {v.project_score :<10}| {v.final_score :<15}| {v.academic_rank :<15}")

    def validate_input (self, prompt: str, type_input: str = "str"):
        while True: 
            user_input = input(prompt)

            if not user_input:
                print("Dữ liệu không được để rỗng!")
                continue

            if type_input == "float":
                try:
                    value = float(user_input)
                    if value < 0.0 or value > 10.0:
                        print("Số điểm chỉ được nằm trong khoảng (0.0 - 10.0)")
                        continue
                    return value
                except ValueError:
                    print("Dữ liệu không hợp lệ!")
                    continue
            return user_input

    def add_student(self):
        while True:
            stu_id = self.validate_input("Nhập mã SV muốn thêm: ")
            for i, v in enumerate(self.students):
                if stu_id.upper() == v.id.upper():
                    print("Mã sinh viên đã tồn tại!")
                    break
            else:

                break

        stu_name = self.validate_input("Nhập tên sinh viên: ")
        theory_score = self.validate_input("Nhập điểm lý thuyết: ", "float")
        practice_score = self.validate_input("Nhập điểm thực hành: ", "float")
        project_score = self.validate_input("Nhập điểm đồ án: ", "float")

        new_stu = Student(stu_id, stu_name, theory_score, practice_score, project_score)
        self.students.append(new_stu)
        new_stu.calculate_final_score()
        new_stu.classify_academic_rank()

        print("Đã thêm thành công!")


    def update_student(self):
        if not self.students:
            print("Danh sách rỗng!")
            return
        stu_id = self.validate_input("Nhập mã SV muốn cập nhật: ")
        for i, v in enumerate(self.students):
            if stu_id.upper() == v.id.upper():
                v.theory_score = self.validate_input("Nhập điểm lý thuyết Cần cập nhật: ", "float")
                v.practice_score = self.validate_input("Nhập điểm thực hành: ", "float")
                v.project_score = self.validate_input("Nhập điểm đồ án: ", "float")

                v.calculate_final_score()
                v.classify_academic_rank()
                print("Cập nhật thành công")
                break
        else:
            print("Không tìm thấy mã SV!")
            return

    def delete_student(self):
        if not self.students:
            print("Danh sách rỗng!")
            return
        stu_id = self.validate_input("Nhập mã SV muốn thêm: ")
        for i, v in enumerate(self.students):
            if stu_id.upper() == v.id.upper():
                print("Bạn có chắc muốn xóa sinh viên này không? (Y/N)")
                mini_choice = self.validate_input("")
                if mini_choice.upper() == "Y":
                    self.students.pop(i)
                    print("Bạn xóa thành công")
                    break
                else:
                    print("Bạn đã không xóa sinh viên!")
                    break
        else:
            print("Không tìm thấy mã SV!")

    def search_student(self):
        if not self.students:
            print("Danh sách rỗng!")
            return

        flag = False
        stu_name = self.validate_input("Nhập tên SV: ")
        for i, v in enumerate(self.students):
            if stu_name.title() in v.name.title():
                flag = True
                print(f"{v.id:<6}| {v.name:<20}| {v.theory_score :<15}| {v.practice_score :<15}| {v.project_score :<10}| {v.final_score :<15}| {v.academic_rank :<15}")

        if not flag:
            print("Không tìm thấy tên")

def menu():
    print("""
================ MENU ================
1. Hiển thị danh sách sinh viên
2. Thêm sinh viên mới
3. Cập nhật thông tin sinh viên
4. Xóa sinh viên
5. Tìm kiếm sinh viên theo tên
6. Thoát
=====================================
""")

def main():
    Manager = StudentManager()
    while True:
        menu()
        choice = input("Nhập lựa chọn của bạn: ").strip()

        match choice:
            case "1":
                print("---- Hiển thị ------")
                Manager.show_student()
            case "2":
                print("----- Thêm --------")
                Manager.add_student()
            case "3":
                print('------ Cập nhật ------')
                Manager.update_student()
            case "4":
                print('------- Xóa --------')
                Manager.delete_student()
            case "5":
                print('----- Tìm kiếm ------')
                Manager.search_student()
            case "6":
                print("Cảm ơn đã sử dụng hệ thống!")
                return
            case _:
                print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()