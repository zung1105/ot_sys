# plc_control.py
import snap7
from snap7.type import Areas
from snap7.util import set_bool

PLC_IP = '192.168.0.3'  # Địa chỉ IP PLC
RACK = 0
SLOT = 1

def connect_plc():
    plc = snap7.client.Client()
    
    plc.connect(PLC_IP, RACK, SLOT)
    return plc

def set_do1(state: bool):
    """
    Bật hoặc tắt DO1 (bit 0 của byte 0 trong PA)
    :param state: True để BẬT, False để TẮT
    """
    plc = connect_plc()
    try:
        raw = plc.read_area(Areas.PA, 0, 0, 1)  # Đọc byte 0 của Process Output
        buf = bytearray(raw)
        set_bool(buf, 0, 0, state)  # Sửa bit 0
        plc.write_area(Areas.PA, 0, 0, buf)
        print(f"DO1 đã {'BẬT' if state else 'TẮT'}")
    finally:
        plc.disconnect()

# Chạy thử khi chạy trực tiếp
if __name__ == '__main__':
    while True:
        cmd = input("Nhập 1 để BẬT, 0 để TẮT, q để thoát: ").strip()
        if cmd == '1':
            set_do1(True)
        elif cmd == '0':
            set_do1(False)
        elif cmd.lower() in ('q', 'exit'):
            print("Thoát chương trình.")
            break
        else:
            print("Giá trị không hợp lệ. Vui lòng nhập 1, 0 hoặc q.")
