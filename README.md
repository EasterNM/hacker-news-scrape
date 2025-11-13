# 📰 News Scraper - ตัวดึงข้อมูลข่าว Hacker News

โปรแกรมเพื่อดึงข้อมูลหัวข้อข่าวล่าสุดจาก **Hacker News** โดยใช้เทคนิค Web Scraping

## 🎯 วัตถุประสงค์

- ดึงเนื้อหา HTML จากเว็บไซต์ Hacker News
- วิเคราะห์และแยกเฉพาะหัวข้อข่าว
- แสดงรายการข่าวล่าสุดบนหน้าจอ

## 📋 ความต้องการ (Requirements)

- **Python 3.x**
- **requests** - สำหรับดึงข้อมูลจาก URL
- **beautifulsoup4** - สำหรับวิเคราะห์ HTML
- **lxml** - parser สำหรับ BeautifulSoup

## 🛠️ การติดตั้ง (Installation)

### 1. ติดตั้ง Python packages

```bash
pip install requests beautifulsoup4 lxml
```

หรือใช้ requirements file (ถ้ามี):

```bash
pip install -r requirements.txt
```

## 🚀 วิธีใช้งาน (Usage)

เรียกใช้โปรแกรมด้วยคำสั่ง:

```bash
python scrape.py
```

### ผลลัพธ์ที่ได้

โปรแกรมจะแสดง:
- 📰 รายการหัวข้อข่าวล่าสุดจาก Hacker News
- 🔢 ลำดับเลขที่ของแต่ละหัวข้อ
- ✅ จำนวนหัวข้อข่าวทั้งหมดที่ดึงได้

### ตัวอย่างผลลัพธ์

```
==============================
📰 หัวข้อข่าวล่าสุดจาก Hacker News
==============================
1. Title of first news
2. Title of second news
3. Title of third news
...
==============================
ดึงข้อมูลสำเร็จ! พบทั้งหมด 30 หัวข้อ
```

## 📝 โครงสร้างโปรแกรม

### ฟังก์ชันหลัก

#### `fetch_page(url)`
- **หน้าที่**: ดึงเนื้อหา HTML ดิบๆ จาก URL ที่กำหนด
- **พารามิเตอร์**: `url` (URL ของเว็บไซต์)
- **ส่งคืน**: HTML content หรือ `None` ถ้าเกิดข้อผิดพลาด
- **จัดการข้อผิดพลาด**: HTTP Error, Connection Error

#### `parse_headlines(html_content)`
- **หน้าที่**: วิเคราะห์ HTML และดึงเฉพาะหัวข้อข่าว
- **พารามิเตอร์**: `html_content` (เนื้อหา HTML)
- **ส่งคืน**: รายการหัวข้อข่าว (list)
- **ใช้ CSS Selector**: `span.titleline > a`

## 🔧 ตัวแปรสำคัญ

- **TARGET_URL**: URL เป้าหมายสำหรับดึงข้อมูล (ค่าปัจจุบัน: `https://news.ycombinator.com/`)
- **User-Agent**: ใช้ Chrome browser identity เพื่อหลีกเลี่ยงการปฏิเสธ request
- **timeout**: ระเวลารอการเชื่อมต่อ (10 วินาที)

## ⚠️ หมายเหตุสำคัญ

1. **โครงสร้างเว็บอาจเปลี่ยนแปลง**: หากเว็บ Hacker News เปลี่ยน HTML structure อาจต้องปรับปรุง CSS Selector
2. **Respect Robots.txt**: ตรวจสอบเงื่อนไขการใช้งานของเว็บไซต์ก่อนสกระ
3. **Rate Limiting**: อย่าดึงข้อมูลบ่อยเกินไปเพื่อหลีกเลี่ยง IP ban
4. **User-Agent**: โปรแกรมระบุตัวตนด้วย User-Agent เพื่อความปลอดภัย

## 🐛 การแก้ไขปัญหา (Troubleshooting)

### ❌ เงาน "ไม่สามารถเชื่อมต่อได้"
- ตรวจสอบการเชื่อมต่อ internet
- ตรวจสอบ URL ว่าถูกต้องหรือไม่
- ลองใช้ proxy ถ้า IP ถูก block

### ❌ เงาน "ไม่พบหัวข้อข่าว"
- เว็บ Hacker News อาจเปลี่ยน HTML structure
- ต้องอัปเดต CSS Selector ใหม่
- ใช้ Developer Tools (F12) เพื่อตรวจสอบ

### ❌ ModuleNotFoundError
- ต้องติดตั้ง packages ให้ครบถ้วน
- ลองใช้: `pip install -r requirements.txt`

## 📦 Dependencies

| Package | เวอร์ชัน | วัตถุประสงค์ |
|---------|---------|-----------|
| requests | >= 2.25.0 | ดึงข้อมูลจาก HTTP URL |
| beautifulsoup4 | >= 4.9.0 | วิเคราะห์ HTML |
| lxml | >= 4.6.0 | Parser สำหรับ HTML |

## 📄 License

โปรแกรมนี้เป็นตัวอย่างการเรียนรู้ Python

## 👨‍💻 ผู้พัฒนา

สร้างขึ้นเป็นส่วนหนึ่งของ CATCODE Project

---

**หมายเหตุ**: โปรแกรมนี้ให้ไว้เพื่อการศึกษาเท่านั้น โปรดใช้อย่างมีความรับผิดชอบ
