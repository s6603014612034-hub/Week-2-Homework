#include <WiFi.h>

// กำหนดชื่อและรหัสผ่านสำหรับ Wi-Fi ที่ ESP32 จะปล่อยออกมา
const char* ap_ssid     = "ESP32_Network";
const char* ap_password = "123456789"; // ต้องมีความยาวอย่างน้อย 8 ตัวอักษร

void setup() {
  Serial.begin(115200);
  Serial.println();
  Serial.println("กำลังตั้งค่า Access Point...");

  // เริ่มปล่อยสัญญาณ Wi-Fi
  WiFi.softAP(ap_ssid, ap_password);

  IPAddress myIP = WiFi.softAPIP();
  Serial.print("ปล่อย Wi-Fi สำเร็จ! ชื่อ: ");
  Serial.println(ap_ssid);
  Serial.print("Access Point IP address: ");
  Serial.println(myIP); // โดยปกติค่าเริ่มต้นจะเป็น 192.168.4.1
}

void loop() {
  // บอร์ดกำลังปล่อยสัญญาณ Wi-Fi ตลอดเวลา
}
