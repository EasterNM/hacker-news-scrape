import requests
from bs4 import BeautifulSoup
import sys

# 1. กำหนด URL เป้าหมาย
TARGET_URL = "https://news.ycombinator.com/"

def fetch_page(url):
    """
    ดึงเนื้อหา HTML ดิบๆ จาก URL ที่กำหนด
    """
    print(f"กำลังดึงข้อมูลจาก: {url}...")
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36'
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        
        # เช็คว่า request สำเร็จหรือไม่
        response.raise_for_status() 
        
        # คืนค่าเป็น Text HTML
        return response.text
        
    except requests.exceptions.HTTPError as err:
        print(f"Error: HTTP Error ({err.response.status_code})")
    except requests.exceptions.RequestException as e:
        print(f"Error: ไม่สามารถเชื่อมต่อได้ ({e})")
        
    return None

def parse_headlines(html_content):
    """
    ใช้ BeautifulSoup "อ่าน" HTML และดึงเฉพาะหัวข้อข่าว
    """
    print("กำลังวิเคราะห์ข้อมูล (Parsing)...")
    try:
        # 1. สร้าง "ซุป" จาก HTML โดยใช้ parser 'lxml'
        soup = BeautifulSoup(html_content, 'lxml')
        
        # 2. ค้นหา Tag ที่ต้องการ
        # เราได้ "ส่อง" (Inspect) เว็บ Hacker News มาแล้ว
        # และพบว่าหัวข้อข่าวทั้งหมดจะอยู่ใน tag <span> ที่มี class="titleline"
        # และภายในนั้นจะมี tag <a>
        
        # เราใช้ CSS Selector ที่แม่นยำ:
        # "ค้นหา tag <a> ที่อยู่ภายใน tag <span> ที่มี class 'titleline'"
        headline_tags = soup.select("span.titleline > a")
        
        if not headline_tags:
            print("ไม่พบหัวข้อข่าว (โครงสร้างเว็บอาจเปลี่ยนไป)")
            return []

        # 3. ดึงข้อความ (text) ออกจาก tag
        headlines = []
        for tag in headline_tags:
            headlines.append(tag.get_text())
            
        return headlines

    except Exception as e:
        print(f"Error: เกิดข้อผิดพลาดตอน Parse HTML: {e}")
        return []

# --- ส่วนหลักของโปรแกรม (Main Program) ---
if __name__ == "__main__":
    
    # 1. ดึง HTML
    html_data = fetch_page(TARGET_URL)
    
    if html_data:
        # 2. แยกข้อมูล
        headlines_list = parse_headlines(html_data)
        
        if headlines_list:
            print("\n" + "=" * 30)
            print("📰 หัวข้อข่าวล่าสุดจาก Hacker News")
            print("=" * 30)
            
            # 3. แสดงผล
            # (enumerate ใช้สร้างลำดับเลข 1, 2, 3...)
            for i, title in enumerate(headlines_list, 1):
                print(f"{i}. {title}")
                
            print("\n" + "=" * 30)
            print(f"ดึงข้อมูลสำเร็จ! พบทั้งหมด {len(headlines_list)} หัวข้อ")