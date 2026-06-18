# 1. Phân tích và thiết kế giải pháp
# Sơ đồ cấu trúc:

# Champion là một Abstract Base Class (Lớp trừu tượng) đóng vai trò là khuôn mẫu gốc. Lớp này không thể khởi tạo trực tiếp.

# Hai lớp Warrior và Mage kế thừa (Inheritance) từ Champion, sử dụng hàm super() để tái sử dụng việc khởi tạo các thuộc tính cơ bản (champion_id, name, base_hp, base_atk).

# Phân tích Đa hình (Polymorphism):

# Phương thức calculate_skill_damage() được khai báo trừu tượng ở lớp cha Champion và được ghi đè (override) ở các lớp con.

# Nhờ tính đa hình, khi hệ thống duyệt qua danh sách các tướng và gọi hero.calculate_skill_damage(), nó không cần biết chính xác đó là Warrior hay Mage. Mỗi đối tượng sẽ tự động áp dụng đúng công thức của riêng nó. Nếu sau này Studio muốn thêm hệ Assassin, chỉ cần tạo class mới kế thừa Champion và định nghĩa lại hàm này mà không làm ảnh hưởng đến cấu trúc code cũ (không cần thêm if-else).

# Phân tích Nạp chồng toán tử (Operator Overloading):

# Hàm __add__(self, other) được nạp chồng để thực hiện phép cộng. Khi cộng hai quân cờ, nó sẽ lấy điểm chiến lực của cả hai cộng lại.

# Đặc biệt: Để dùng được hàm sum() trong Python (mặc định bắt đầu cộng từ số nguyên 0), ta cần xử lý trường hợp other là một số thực hoặc số nguyên trong cả hàm __add__ và __radd__ (Right Add). Điều này giúp hệ thống cộng dồn chiến lực liên tục mà không bị lỗi kiểu dữ liệu.

from abc import ABC, abstractmethod

class Champion(ABC):
    """Lớp trừu tượng đại diện cho một quân cờ cơ bản trong hệ thống."""
    
    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name
        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self):
        """Tính toán lượng sát thương kỹ năng theo từng hệ/tộc."""
        pass

    def get_combat_power(self):
        """Tính tổng điểm chiến lực của quân cờ."""
        return self.base_hp + (self.calculate_skill_damage() * 1.5)

    def __add__(self, other):
        """Nạp chồng toán tử + để cộng điểm chiến lực."""
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()
        elif isinstance(other, (int, float)):
            return self.get_combat_power() + other
        return NotImplemented

    def __radd__(self, other):
        """Hỗ trợ cộng dồn từ số 0 (ví dụ khi dùng hàm sum)."""
        if other == 0:
            return self.get_combat_power()
        return self.__add__(other)

    def __gt__(self, other):
        """Nạp chồng toán tử > để so sánh điểm chiến lực giữa 2 quân cờ."""
        if isinstance(other, Champion):
            return self.get_combat_power() > other.get_combat_power()
        return NotImplemented


class Warrior(Champion):
    """Lớp con đại diện cho hệ Chiến binh (Warrior)."""
    
    def __init__(self, champion_id, name, base_hp, base_atk, shield_bonus):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        """Sát thương Warrior = Cử bản * 2 + Giáp cộng thêm."""
        return (self.base_atk * 2) + self.shield_bonus

    def __str__(self):
        return f"{self.champion_id:<6} | {self.name:<20} | Warrior  | {self.base_hp:<5} | {self.base_atk:<5} | Armor: {self.shield_bonus:<11} | {int(self.get_combat_power())}"


class Mage(Champion):
    """Lớp con đại diện cho hệ Pháp sư (Mage)."""
    
    def __init__(self, champion_id, name, base_hp, base_atk, ability_power):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power

    def calculate_skill_damage(self):
        """Sát thương Mage = Cơ bản * Hệ số sức mạnh phép thuật."""
        return self.base_atk * self.ability_power

    def __str__(self):
        return f"{self.champion_id:<6} | {self.name:<20} | Mage     | {self.base_hp:<5} | {self.base_atk:<5} | Mana: {self.ability_power:<12} | {int(self.get_combat_power())}"


class AutoBattlerManager:
    """Lớp quản lý hệ thống trò chơi và bể tướng."""
    
    def __init__(self):
        self.champion_pool = {
            "WAR01": Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
            "WAR02": Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
            "MAG01": Mage("MAG01", "Rikkei Wizard", 800, 500, 250)
        }

    def display_champions(self):
        print("\n--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")
        print(f"{'Mã':<6} | {'Tên tướng':<20} | {'Hệ':<8} | {'HP':<5} | {'ATK':<5} | {'Chỉ số riêng':<17} | Chiến lực")
        print("-" * 85)
        for champion in self.champion_pool.values():
            print(champion)
        print("-" * 85)

    def add_champion(self):
        print("\n--- THÊM QUÂN CỜ MỚI ---")
        try:
            champ_type = input("Chọn Hệ (1 - Warrior, 2 - Mage): ").strip()
            if champ_type not in ['1', '2']:
                print("Lựa chọn không hợp lệ.")
                return

            champ_id = input("Nhập mã tướng: ").strip().upper()
            if champ_id in self.champion_pool:
                print("Lỗi: Mã tướng đã tồn tại!")
                return

            name = input("Nhập tên tướng: ").strip()
            base_hp = int(input("Nhập HP: "))
            base_atk = int(input("Nhập ATK: "))

            if champ_type == '1':
                shield = int(input("Nhập Armor (Giáp cộng thêm): "))
                new_champ = Warrior(champ_id, name, base_hp, base_atk, shield)
                sys_type = "Warrior"
            else:
                ap = float(input("Nhập Mana/AP (Hệ số SMPT): "))
                new_champ = Mage(champ_id, name, base_hp, base_atk, ap)
                sys_type = "Mage"

            self.champion_pool[champ_id] = new_champ
            print(f"\nThêm tướng {sys_type} thành công!")
            print(f"Mã: {new_champ.champion_id} | Tên: {new_champ.name} | Chiến lực: {int(new_champ.get_combat_power())}")

        except ValueError:
            print("Lỗi: Vui lòng nhập đúng định dạng số cho các chỉ số!")

    def compare_champions(self):
        print("\n--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---")
        id1 = input("Nhập mã tướng thứ nhất: ").strip().upper()
        id2 = input("Nhập mã tướng thứ hai: ").strip().upper()

        if id1 not in self.champion_pool or id2 not in self.champion_pool:
            print("Lỗi: Một trong hai mã tướng không tồn tại.")
            return

        champ1 = self.champion_pool[id1]
        champ2 = self.champion_pool[id2]

        print("Thông tin so sánh:")
        print(f"{champ1.champion_id} - {champ1.name} | Hệ: {champ1.__class__.__name__:<7} | Chiến lực: {int(champ1.get_combat_power())}")
        print(f"{champ2.champion_id} - {champ2.name} | Hệ: {champ2.__class__.__name__:<7} | Chiến lực: {int(champ2.get_combat_power())}")

        if champ1 > champ2:
            print(f"Kết quả: {champ1.champion_id} - {champ1.name} mạnh hơn {champ2.champion_id} - {champ2.name}.")
        elif champ2 > champ1:
            print(f"Kết quả: {champ2.champion_id} - {champ2.name} mạnh hơn {champ1.champion_id} - {champ1.name}.")
        else:
            print("Kết quả: Hai tướng có sức mạnh ngang nhau.")

    def calculate_team_power(self):
        print("\n--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH RA SÂN ---")
        input_str = input("Nhập danh sách mã tướng, cách nhau bằng dấu phẩy: ").strip()
        if not input_str:
            return

        team_ids = [cid.strip().upper() for cid in input_str.split(",")]
        team = []

        print("Danh sách đội hình:")
        for idx, cid in enumerate(team_ids, 1):
            if cid in self.champion_pool:
                champ = self.champion_pool[cid]
                team.append(champ)
                print(f"{idx}. {champ.champion_id} - {champ.name} | Chiến lực: {int(champ.get_combat_power())}")
            else:
                print(f"{idx}. Mã tướng {cid} không hợp lệ, bỏ qua!")

        if team:
            total_power = sum(team)
            print(f"Tổng chiến lực đội hình: {int(total_power)}")
        else:
            print("Đội hình không có tướng nào hợp lệ.")

    def run(self):
        while True:
            print("\n===== RIKKEI RPG - AUTO-BATTLER MANAGER =====")
            print("1. Hiển thị bể tướng hiện có")
            print("2. Thêm quân cờ mới")
            print("3. So sánh 2 quân cờ")
            print("4. Tính tổng chiến lực Đội Hình Ra Sân")
            print("5. Thoát chương trình")
            
            choice = input("Chọn chức năng (1-5): ").strip()
            
            if choice == '1':
                self.display_champions()
            elif choice == '2':
                self.add_champion()
            elif choice == '3':
                self.compare_champions()
            elif choice == '4':
                self.calculate_team_power()
            elif choice == '5':
                print("Cảm ơn bạn đã sử dụng Rikkei RPG - Auto-Battler Manager!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng chọn lại.")


if __name__ == "__main__":
    app = AutoBattlerManager()
    app.run()