import time
import random
import sys
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException, WebDriverException
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService

# --- KONFIGURASI ---
FORM_URL = "LINK TARGET"
TOTAL_RESPONSES = 183

def get_driver():
    """Membuat instance driver baru dengan Auto-Installer"""
    options = webdriver.ChromeOptions()
    options.add_argument("--disable-infobars")
    options.add_argument("start-maximized")
    
    # Auto-install ChromeDriver matching installed Chrome
    service = ChromeService(ChromeDriverManager().install())
    return webdriver.Chrome(service=service, options=options)

def get_weighted_choice(options, weights):
    return random.choices(options, weights=weights, k=1)[0]

def scroll_and_click(driver, element):
    try:
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        time.sleep(0.2)
        element.click()
        return True
    except:
        try:
            driver.execute_script("arguments[0].click();", element)
            return True
        except:
            return False

def fill_form(driver, iteration_num, persona):
    print(f"\n--- [Validasi] Mengisi Respon ke-{iteration_num} | Persona: {persona} ---")
    driver.get(FORM_URL)
    
    # Wait for form to load
    try:
        WebDriverWait(driver, 20).until(
            EC.presence_of_element_located((By.XPATH, "//div[@role='listitem']"))
        )
    except TimeoutException:
        print("   [!] Timeout loading form. Retrying...")
        return False

    time.sleep(2) # Give time for all dynamic elements
    
    # Ambil semua blok pertanyaan utama
    # 1 Blok bisa berisi 1 pertanyaan biasa ATAU 1 Grid (banyak pertanyaan)
    question_blocks = driver.find_elements(By.XPATH, "//div[@role='listitem']")
    print(f"   Terdeteksi {len(question_blocks)} blok pertanyaan.")
    
    total_answered_in_iteration = 0
    
    for i, block in enumerate(question_blocks):
        # Scroll ke blok
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", block)
        
        # Cek apakah ini GRID?
        grid_rows = block.find_elements(By.XPATH, ".//div[@role='radiogroup'] | .//tr")
        valid_rows = []
        for row in grid_rows:
            if row.find_elements(By.XPATH, ".//div[@role='radio'] | .//div[@role='checkbox']"):
                valid_rows.append(row)
        
        if len(valid_rows) > 1:
            # --- TIPE GRID (BANYAK SOAL DALAM 1 BLOK) ---
            for row in valid_rows:
                # Coba cari teks sub-soal di row
                try:
                    row_text_el = row.find_element(By.XPATH, ".//div[contains(@class, ' content')] | .//span")
                    row_text = row_text_el.text
                except:
                    row_text = block.text.split("\n")[0] # Fallback ke judul utama jika ga nemu

                process_answer(driver, row, row_text, persona)
                total_answered_in_iteration += 1
                time.sleep(0.1)
                
        else:
            # --- TIPE BIASA (1 SOAL 1 BLOK) ---
            # Ambil judul utama
            try:
                title_el = block.find_element(By.XPATH, ".//div[contains(@class, 'title') or @role='heading']")
                q_text = title_el.text
            except:
                q_text = block.text.split("\n")[0]
            
            process_answer(driver, block, q_text, persona)
            total_answered_in_iteration += 1
            
        time.sleep(0.2)

    print(f"   Total {total_answered_in_iteration} sub-soal diproses.")

    # 2. SUBMIT
    time.sleep(1)
    try:
        btns = driver.find_elements(By.XPATH, "//div[@role='button']")
        for btn in btns:
            if btn.text.strip().lower() in ["kirim", "submit", "send"]:
                scroll_and_click(driver, btn)
                break
    except:
        pass
        
    # 3. VALIDATION (Check if still on page with errors)
    time.sleep(2)
    try:
        # Cek error "Pertanyaan ini wajib diisi"
        errors = driver.find_elements(By.XPATH, "//div[contains(text(), 'wajib diisi') or contains(text(), 'required question')]")
        if errors:
            print(f"   [!] Ada {len(errors)} pertanyaan terlewat! Mencoba mengisi ulang...")
            for err in errors:
                try:
                    # Cari container terdekat (bisa blok atau row grid)
                    # Kita cari radio group terdekat
                    container = err.find_element(By.XPATH, "./ancestor::div[@role='radiogroup'] | ./ancestor::div[@role='listitem']")
                    
                    # Klik random valid option
                    opts = container.find_elements(By.XPATH, ".//div[@role='radio'] | .//div[@role='checkbox']")
                    valid = [o for o in opts if o.is_displayed()]
                    if valid:
                        scroll_and_click(driver, random.choice(valid))
                        time.sleep(0.5)
                except:
                    pass
            
            # Submit again
            btns = driver.find_elements(By.XPATH, "//div[@role='button']")
            for btn in btns:
                if btn.text.strip().lower() in ["kirim", "submit", "send"]:
                    scroll_and_click(driver, btn)
                    break
            time.sleep(2)
    except:
        pass

    # 4. FINAL CHECK SUCCESS
    try:
        WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.XPATH, "//a[contains(text(), 'jawaban lain') or contains(text(), 'another response')]"))
        )
        print("   [OK] Data Terkirim.")
        return True
    except:
        print("   [FAIL] Gagal konfirmasi terkirim.")
        return False

def process_answer(driver, container, text):
    """Logika menjawab 1 soal (baik itu soal biasa atau satu row dari grid)"""
    q_text_lower = text.lower().replace("*", "").strip()
    
    # --- LOGIC MAPPING ---
    
def process_answer(driver, container, text, persona="TARGET"):
    """Logika menjawab 1 soal (baik itu soal biasa atau satu row dari grid)"""
    q_text_lower = text.lower().replace("*", "").strip()
    
    # --- 1. DEMOGRAFI ---

    # A. PROFIL: UNIVERSITAS
    if "universitas" in q_text_lower or "asal kampus" in q_text_lower:
        # Cari input text (jika isian) atau radio
        try:
            input_text = container.find_element(By.TAG_NAME, "input")
            if input_text.get_attribute("type") == "text":
                univ = get_weighted_choice(
                    ["Kampus Contoh A", "Kampus Contoh B"], 
                    [0.62, 0.38]
                )
                input_text.clear()
                input_text.send_keys(univ)
                return
        except:
            pass
            
        # Jika opsi radio
        options = container.find_elements(By.XPATH, ".//div[@role='radio'] | .//label")
        
        target_univ_key = get_weighted_choice(["kampus_a", "kampus_b"], [0.5, 0.5])
        
        # Keyword mapping
        keywords = []
        if target_univ_key == "kampus_a":
            keywords = ["kampus contoh a", "contoh a"]
        else:
            keywords = ["kampus contoh b", "contoh b"]
            
        # Cari opsi yang cocok dengan target terpilih
        for opt in options:
            txt = (opt.text or opt.get_attribute("data-value") or "").lower()
            if any(k in txt for k in keywords):
                scroll_and_click(driver, opt)
                return
        
        # Fallback: Jika target terpilih tidak ketemu opsinya, cari univ lawannya
        fallback_keywords = ["kampus contoh a", "kampus contoh b", "contoh"]
        for opt in options:
            txt = (opt.text or opt.get_attribute("data-value") or "").lower()
            if any(k in txt for k in fallback_keywords):
                scroll_and_click(driver, opt)
                return
        
        valid_opts = [o for o in options if "lain" not in (o.text or "").lower()]
        if valid_opts:
            scroll_and_click(driver, random.choice(valid_opts))
        return

    # B. PROFIL: ANGKATAN
    elif "angkatan" in q_text_lower:
        opts = ["2025", "2024", "2023", "2022", "2021"]
        w    = [0.55,  0.25,   0.10,   0.05,   0.05]
        target = get_weighted_choice(opts, w)
        
        options = container.find_elements(By.XPATH, ".//label | .//div[@role='radio']")
        for opt in options:
            if target in (opt.text or opt.get_attribute("data-value") or ""):
                scroll_and_click(driver, opt)
                return

    # C. PROFIL: GENDER
    elif "jenis kelamin" in q_text_lower or "gender" in q_text_lower:
        target = random.choice(["Laki", "Perempuan"])
        options = container.find_elements(By.XPATH, ".//label | .//div[@role='radio']")
        for opt in options:
            if target in (opt.text or ""):
                scroll_and_click(driver, opt)
                return

    # D. PROFIL: PENGELUARAN
    elif "uang saku" in q_text_lower or "pengeluaran" in q_text_lower:
        target_idx = get_weighted_choice([0, 1, 2, 3], [0.05, 0.4, 0.35, 0.2])
        
        options = container.find_elements(By.XPATH, ".//div[@role='radio'] | .//label")
        options = [o for o in options if o.is_displayed()]
        if len(options) > target_idx:
            scroll_and_click(driver, options[target_idx])
            return

    # E. PROFIL: TEMPAT TINGGAL
    elif "tempat tinggal" in q_text_lower:
        keys = ["orang tua", "indekos", "apartemen", "asrama"]
        w = [0.4, 0.5, 0.05, 0.05] 
        choice = get_weighted_choice(keys, w)
        options = container.find_elements(By.XPATH, ".//div[@role='radio'] | .//label")
        for opt in options:
            if choice in (opt.text or "").lower():
                scroll_and_click(driver, opt)
                return

    # F. PROFIL: AKTIVITAS KAMPUS
    elif "beraktivitas" in q_text_lower:
        keys = ["< 2", "2 - 3", "4 - 5", "> 5"]
        w = [0.05, 0.15, 0.50, 0.30]
        choice = get_weighted_choice(keys, w)
        options = container.find_elements(By.XPATH, ".//div[@role='radio'] | .//label")
        for opt in options:
            if choice in (opt.text or ""):
                scroll_and_click(driver, opt)
                return
    
    # G. STATUS MAHASISWA
    elif "mahasiswa aktif" in q_text_lower:
        options = container.find_elements(By.XPATH, ".//div[@role='radio'] | .//label")
        for opt in options:
            if "ya" in (opt.text or "").lower():
                scroll_and_click(driver, opt)
                return

    # --- 2. VARIABEL INTI (Y, X1...X5) - DIPENGARUHI PERSONA ---
    else:
        # Jika PERSONA = RANDOM, jawab ngasal
        if persona == "RANDOM":
            options = container.find_elements(By.XPATH, ".//div[@role='radio'] | .//div[@role='checkbox']")
            valid_opts = [o for o in options if o.is_displayed()]
            if valid_opts: scroll_and_click(driver, random.choice(valid_opts))
            return

        # Mapping Keywords
        y_keys = ["membeli air minum", "jarang membawa", "memilih membeli air"] 
        x1_keys = ["ratusan tahun", "mikroplastik", "emisi karbon"]
        x2_keys = ["lebih praktis", "mudah didapatkan", "merasa repot"]
        x3_keys = ["rasa atau bau", "meragukan kebersihan", "air kemasan bermerek", "lebih sehat"]
        x4_keys = ["teman-teman", "keluarga", "merasa aneh", "berbeda"]
        x5_keys = ["tersedia stasiun", "memiliki botol", "fasilitas air minum", "pasti akan menggunakannya"]

        # Tentukan Tipe Soal (High/Low Habit)
        if any(k in q_text_lower for k in y_keys):  q_type = "bad_habit" # Soal Kebiasaan Buruk
        elif any(k in q_text_lower for k in x1_keys): q_type = "knowledge"
        elif any(k in q_text_lower for k in x2_keys): q_type = "convenience"
        elif any(k in q_text_lower for k in x3_keys): q_type = "doubt"
        elif any(k in q_text_lower for k in x4_keys): q_type = "social"
        elif any(k in q_text_lower for k in x5_keys): q_type = "facility"
        else: q_type = "other"

        target_score_type = "neutral" 

        # --- LOGIKA PERSONA ---
        if persona == "TARGET": 
            # Persona: skeptical respondent (synthetic test profile)
            if q_type == "bad_habit": target_score_type = "high" # 4-5 (Sering Beli)
            elif q_type == "knowledge": target_score_type = "low" # 1-2 (Kurang Tau)
            elif q_type == "convenience": target_score_type = "high" # 4-5 (Cari Praktis)
            elif q_type == "doubt": target_score_type = "high" # 4-5 (Jijik Refill)
            elif q_type == "social": target_score_type = "high" # 4-5 (Ikut Teman)
            elif q_type == "facility": target_score_type = "low" # 1-2 (Merasa Gak Ada Fasilitas)
            
        elif persona == "CONTRAST":
            # "Eco Conscious" (Kebalikan Target - Untuk Variansi Data)
            # Mahasiswa ini tau lingkungan, bawa botol, gak jijikan.
            if q_type == "bad_habit": target_score_type = "low" # 1-2 (Jarang Beli)
            elif q_type == "knowledge": target_score_type = "high" # 4-5 (Paham Banget)
            elif q_type == "convenience": target_score_type = "low" # 1-2 (Gak Masalah Repot Dikit)
            elif q_type == "doubt": target_score_type = "low" # 1-2 (Percaya Refill)
            elif q_type == "social": target_score_type = "low" # 1-2 (Gak Peduli Kata Teman)
            elif q_type == "facility": target_score_type = "high" # 4-5 (Nemu Aja Fasilitasnya)

        # --- BOBOT SKOR ---
        if target_score_type == "high": # Target 4-5
            points = [1, 2, 3, 4, 5]
            weights = [0.03, 0.07, 0.1, 0.4, 0.4]
            score = get_weighted_choice(points, weights)
            
        elif target_score_type == "low": # Target 1-2
            points = [1, 2, 3, 4, 5]
            weights = [0.4, 0.4, 0.1, 0.07, 0.03]
            score = get_weighted_choice(points, weights)
            
        else: # Random Netral
            points = [1, 2, 3, 4, 5]
            weights = [0.2, 0.2, 0.2, 0.2, 0.2]
            score = get_weighted_choice(points, weights)
            
        # KLIK OPSI SKALA
        options = container.find_elements(By.XPATH, ".//div[@role='radio'] | .//div[@role='checkbox']")
        valid_opts = [o for o in options if o.is_displayed()]
        
        if valid_opts:
            # Map score 1-5 to index
            idx = score - 1
            if idx >= len(valid_opts): idx = len(valid_opts) - 1
            if idx < 0: idx = 0
            scroll_and_click(driver, valid_opts[idx])

def run_loop():
    driver = None
    success_count = 0
    
    # MIXER PROBABILITIES
    # Persona mix for synthetic test responses
    # 20% CONTRAST (Eco Conscious - Untuk Variansi Statistik)
    # 10% RANDOM (Noise)
    personas = ["TARGET"] * 70 + ["CONTRAST"] * 20 + ["RANDOM"] * 10
    
    while success_count < TOTAL_RESPONSES:
        if driver is None:
            try:
                driver = get_driver()
            except Exception as e:
                print(f"Error starting driver: {e}")
                time.sleep(5)
                continue
        
        # Pick Persona for this session
        current_persona = random.choice(personas)
        
        try:
            if fill_form(driver, success_count + 1, current_persona):
                success_count += 1
            else:
                # If failed, refresh/restart
                print("   Restarting session...")
                driver.quit()
                driver = None
        except WebDriverException:
            print("   Browser crash detected. Restarting...")
            try:
                driver.quit()
            except:
                pass
            driver = None
        except Exception as e:
            print(f"   Unexpected error: {e}")
            driver.refresh()
            
    print("\n=== SELESAI 185 RESPONDEN ===")
    if driver:
        driver.quit()

if __name__ == "__main__":
    run_loop()
