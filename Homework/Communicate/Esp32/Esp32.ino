#include <Arduino.h>

#define LED_PIN 2 // LED บนบอร์ด ESP32 ส่วนใหญ่จะอยู่ที่ขา 2

void setup() {
  Serial.begin(115200); // เปิดพอร์ตด้วยความเร็ว 115200 ให้ตรงกับฝั่ง Python
  pinMode(LED_PIN, OUTPUT);
}

void loop() {
  // 1. สุ่มตัวเลขสมมติส่งไปให้คอมพิวเตอร์
  int sensorValue = random(10, 100);
  Serial.print("SensorValue:");
  Serial.println(sensorValue); 

  // 🔥 2. ตัวอย่างการส่งคำสั่งจาก ESP32 ไปยัง Visual Studio (Python)
  // ถ้าค่าเซ็นเซอร์สูงเกิน 80 ให้ส่งข้อความคำสั่งพิเศษไป
  if (sensorValue > 80) {
    Serial.println("CMD:ALERT"); 
  }

  // 3. รอรับคำสั่งที่ส่งมาจาก Visual Studio (Python)
  if (Serial.available() > 0) {
    char incomingChar = Serial.read();
    
    if (incomingChar == 'H') {
      digitalWrite(LED_PIN, HIGH); // เปิดไฟ LED บนบอร์ด
    } else if (incomingChar == 'L') {
      digitalWrite(LED_PIN, LOW);  // ปิดไฟ LED บนบอร์ด
    }
  }
  
  delay(1000); // หน่วงเวลา 1 วินาทีในแต่ละรอบ
}
