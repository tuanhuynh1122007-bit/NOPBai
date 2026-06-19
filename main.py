class Store:
    def __init__(self, id, name, revenue_day, open_days, bonus):
        self.id = id
        self.name = name
        self.revenue_day = revenue_day
        self.open_days = open_days
        self.bonus = bonus
        self.net_revenue = 0
        self.performance_type = "Chưa cập nhật"
        
    def calculate_net_revenue(self):
        self.net_revenue = (self.revenue_day * self.open_days) + self.bonus
        return self.net_revenue

    def classify_performance(self):
        if self.net_revenue >= 30000000:
            self.performance_type = "Cao"
        elif self.net_revenue >= 15000000:
            self.performance_type = "Khá"
        elif self.net_revenue >= 9000000:
            self.performance_type = "Trung bình"
        else: self.performance_type = "Thấp"

class StoreManager:
    def __init__(self):
        self.stores = []
        
    def add_store(self):
        store_id = input("Nhập vào mã Cửa hàng: ")
        store_name = input("Nhập vào tên cửa hàng: ")
        store_revenue = int(input("Nhập vào doanh thu trên 1 ngày: "))
        store_open_days = int(input("Nhập vào số ngày công: "))
        store_bonus = int(input("Nhập vào số tiền thưởng: "))
    
        new_store = Store(store_id, store_name, store_revenue, store_open_days, store_bonus)
        self.stores.append(new_store)
        new_store.calculate_net_revenue()
        new_store.classify_performance()
        print("Thêm cửa hàng thành công!")

    def show_store(self):
        print(f"{"MÃ CH":<5} | {"Tên cửa hàng":<20} | {"Doanh thu ngày":<20} | {"Số ngày mở":<10} | {"Thưởng":<10} | {"Doanh thu thuần":<15} | {"Hiệu năng":<10}")
        for store in self.stores:
            print(f"{store.id:<5} | {store.name:<20} | {store.revenue_day:<20} | {store.open_days:<10} | {store.bonus:<10} | {store.net_revenue:<15} | {store.performance_type:<10}")


    def update_store(self):
        store_id = input("Nhập vào mã của hàng cần cập nhật: ")
        for store in self.stores:
            if (store_id == store.id):
                store_revenue_day = int(input("Nhập vào doanh thu ngày mới: "))
                store_open_days = int(input("Nhập vào số ngày mở cửa mới: "))
                store_bonus = int(input("Nhập vào thưởng mới: "))
                store.revenue_day = store_revenue_day
                store.open_days = store_open_days
                store.bonus = store_bonus
                print("Cập nhật thành công!")
                break
        else:
            print("Không tìm thấy")




# def add_store(store_manager):
#     store_id = input("Nhập vào mã Cửa hàng: ")
#     store_name = input("Nhập vào tên cửa hàng: ")
#     store_revenue = int(input("Nhập vào doanh thu trên 1 ngày: "))
#     store_open_days = int(input("Nhập vào số ngày công: "))
#     store_bonus = int(input("Nhập vào số tiền thưởng: "))
 
#     new_store = Store(store_id, store_name, store_revenue, store_open_days, store_bonus)
#     store_manager.stores.append(new_store)
#     new_store.calculate_net_revenue()
#     new_store.classify_performance()
#     print("Thêm cửa hàng thành công!")

# def show_store(store_manager):
#     print(f"{"MÃ CH":<5} | {"Tên cửa hàng":<20} | {"Doanh thu ngày":<20} | {"Số ngày mở":<10} | {"Thưởng":<10} | {"Doanh thu thuần":<15} | {"Hiệu năng":<10}")
#     for store in store_manager.stores:
#         print(f"{store.id:<5} | {store.name:<20} | {store.revenue_day:<20} | {store.open_days:<10} | {store.bonus:<10} | {store.net_revenue:<15} | {store.performance_type:<10}")

def menu():
    print("""
================ MENU ================
1. Hiển thị danh sách cửa hàng
2. Thêm cửa hàng mới
3. Cập nhật thông tin cửa hàng
4. Xóa cửa hàng
5. Tìm kiếm cửa hàng
6. Thống kê hiệu năng
7. Thoát
=====================================
""")
    
def main():
    # store = Store(1, "Tuấn", 10000, 20, 100)
    store_manager = StoreManager()
    # store_manager.stores.append(store)
    # print(f"Đây là Tổng doanh thu trước khi tính toán: {store_manager.stores[1].net_revenue}")
    # store_manager.stores[1].calculate_net_revenue()
    # print(f"Đây là doanh thu ngày: {store_manager.stores[1].revenue_day}")

    # print(f"Đây là Tổng doanh thu sau khi tính toán: {store_manager.stores[1].net_revenue}")
    while True:
        menu()
        choice = input("Nhập lựa chọn của bạn: ")

        match choice:
            case "1":     
                store_manager.show_store()
            case "2":
                store_manager.add_store()
            case "3":
                store_manager.update_store()
            case "7":
                print("Thoát chương trình!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()