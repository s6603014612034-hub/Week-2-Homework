import serial
import time
import webbrowser  # เอาไว้ลองเปิดเว็บเมื่อบอร์ดสั่งมา

# ⚠️ ตรวจสอบและเปลี่ยนเลข COM Port ให้ตรงกับเครื่องของคุณ (เช่น 'COM8')
COM_PORT = 'COM8'  
BAUD_RATE = 115200

try:
    # เริ่มต้นเชื่อมต่อ Serial Port
    ser = serial.Serial(COM_PORT, BAUD_RATE, timeout=1)
    time.sleep(2) # รอระบบบอร์ดและคอมพิวเตอร์ตั้งตัว 2 วินาที
    print(f"เชื่อมต่อกับ {COM_PORT} สำเร็จแล้ว!")

    # ตัวแปรสำหรับช่วยสลับสถานะส่งคำสั่งไปเปิด-ปิดไฟที่บอร์ด
    led_status = True
    last_send_time = time.time()

    while True:
        # --- 🔁 1. ฝั่งรับข้อมูล และรับคำสั่งจาก ESP32 ---
        if ser.in_waiting > 0:
            # อ่านข้อมูลและใส่ errors='ignore' เพื่อป้องกันปัญหาสัญญาณรบกวนช่วงเริ่มต้นบึ้มโปรแกรม
            data = ser.readline().decode('utf-8', errors='ignore').rstrip()
            print(f"ข้อความจากบอร์ด: {data}")

            # 💡 ดักจับคำสั่งที่ ESP32 ส่งมาสั่งคอมพิวเตอร์
            if "CMD:ALERT" in data:
                print("🚨 [ESP32 สั่งคอมฯ] แจ้งเตือน! ค่าเซ็นเซอร์สูงเกินกำหนดแล้ว!")
                # ตัวอย่างการสั่งการคอมพิวเตอร์: สั่งให้เปิด Google Chrome ขึ้นมาโดยอัตโนมัติ
                # webbrowser.open('https://www.google.com') 

        # --- 🔁 2. ฝั่งส่งคำสั่งจากคอมพิวเตอร์ ไปยัง ESP32 ---
        # ส่งคำสั่งทุกๆ 2 วินาที (ไม่ส่งรัวเกินไปเพื่อไม่ให้บอร์ดค้าง)
        if time.time() - last_send_time > 2:
            if led_status:
                ser.write(b'H') # ส่ง byte 'H' ไปสั่งบอร์ดให้เปิดไฟ
                print("--- คอมพิวเตอร์ส่งคำสั่ง: เปิดไฟ (H) ---")
            else:
                ser.write(b'L') # ส่ง byte 'L' ไปสั่งบอร์ดให้ปิดไฟ
                print("--- คอมพิวเตอร์ส่งคำสั่ง: ปิดไฟ (L) ---")
            
            led_status = not led_status  # สลับสถานะเปิด/ปิด
            last_send_time = time.time() # รีเซ็ตเวลารอบส่งใหม่

except serial.SerialException as e:
    print(f"เกิดข้อผิดพลาดในการเชื่อมต่อ: {e}")
except KeyboardInterrupt:
    print("\nปิดโปรแกรมการทำงานด้วยคีย์บอร์ด")
finally:
    # ปิดพอร์ตเสร็จสรรพเมื่อเลิกใช้งาน ป้องกันพอร์ตค้าง
    if 'ser' in locals() and ser.is_open:
        ser.close()
        print("ปิด Serial Port เรียบร้อย")