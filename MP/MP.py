import logging

def show_devices(devices):
    if not devices:
        print("He thong chua co thiet bi nao.")
        return

    print(f"{'ID':<8}{'Location':<25}{'Old':<12}{'New':<12}{'Status':<12}")
    print("-" * 70)

    for device in devices:
        print(
            f"{device['id']:<8}"
            f"{device['location']:<25}"
            f"{device['old_index']:<12}"
            f"{device['new_index']:<12}"
            f"{device['status']:<12}"
        )


def input_non_negative_number(message):
    while True:
        try:
            value = float(input(message))
            if value < 0:
                print("Gia tri phai >= 0. Vui long nhap lai!")
                continue
            return value
        except ValueError:
            print("Du lieu khong hop le. Vui long nhap so!")


def find_device_by_id(devices, device_id):
    for device in devices:
        if device["id"].upper() == device_id.upper():
            return device
    return None


def update_indices(devices):
    device_id = input("Nhap ma thiet bi: ").strip()

    device = find_device_by_id(devices, device_id)
    if not device:
        print("ERR-E01: Khong tim thay ma thiet bi!")
        return

    old_index = input_non_negative_number("Nhap chi so cu: ")

    while True:
        new_index = input_non_negative_number("Nhap chi so moi: ")
        if new_index < old_index:
            print("ERR-E02: Chi so moi khong duoc nho hon chi so cu!")
        else:
            break

    device["old_index"] = old_index
    device["new_index"] = new_index

    logging.info(f"Cap nhat chi so thanh cong cho thiet bi {device_id}")
    print("Cap nhat thanh cong!")


def activate_overload(devices):
    device_id = input("Nhap ma thiet bi can kiem tra: ").strip()

    device = find_device_by_id(devices, device_id)

    if not device:
        print("ERR-E01: Khong tim thay ma thiet bi!")
        return

    if device["status"] == "Overload":
        print("ERR-E04: Thiet bi da o trang thai Overload!")
        return

    consumption = device["new_index"] - device["old_index"]

    if consumption > 5000:
        device["status"] = "Overload"
        logging.warning(
            f"Thiet bi {device['id']} vuot nguong tieu thu ({consumption} kWh)"
        )
        print("Kich hoat canh bao qua tai thanh cong!")
    else:
        print("Thiet bi chua vuot nguong qua tai.")


def calculate_energy_financials(devices):
    total_consumption = sum(
        device["new_index"] - device["old_index"]
        for device in devices
    )

    unit_price = 3000
    total_cost = total_consumption * unit_price

    discount_percent = 3 if total_consumption >= 50000 else 0

    final_cost = total_cost - (total_cost * discount_percent / 100)

    return total_consumption, discount_percent, final_cost


def show_financial_report(devices):
    total_consumption, discount_percent, final_cost = (
        calculate_energy_financials(devices)
    )

    print("\\n===== BAO CAO NANG LUONG =====")
    print(f"Tong dien tieu thu : {total_consumption:,.0f} kWh")
    print(f"Chiet khau ap dung : {discount_percent}%")
    print(f"Tong tien sau giam : {final_cost:,.0f} VND")


def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    devices = [
        {
            "id": "M01",
            "location": "Mechanical Shop A",
            "old_index": 1200,
            "new_index": 4500,
            "status": "Normal"
        },
        {
            "id": "M02",
            "location": "Assembly Line B",
            "old_index": 2300,
            "new_index": 8500,
            "status": "Overload"
        },
        {
            "id": "M03",
            "location": "Packaging Area",
            "old_index": 1000,
            "new_index": 7200,
            "status": "Normal"
        }
    ]

    while True:
        print("\\n===== SMART ENERGY MONITOR =====")
        print("1. Xem danh sach thiet bi")
        print("2. Cap nhat chi so dien")
        print("3. Kich hoat canh bao qua tai")
        print("4. Tinh tong dien & chi phi")
        print("5. Thoat")

        try:
            choice = int(input("Nhap lua chon: "))

            if choice == 1:
                show_devices(devices)

            elif choice == 2:
                update_indices(devices)

            elif choice == 3:
                activate_overload(devices)

            elif choice == 4:
                show_financial_report(devices)

            elif choice == 5:
                print("Tam biet! Hen gap lai.")
                break

            else:
                print("Lua chon khong hop le!")

        except ValueError:
            print("Vui long nhap so hop le!")


if __name__ == "__main__":
    main()
