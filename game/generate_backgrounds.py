import os

def create_svg(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content.strip())
    print(f"Generated: {path}")

# ==============================================================================
# BACKGROUND 2: GANG PERKAMPUNGAN & WARUNG MADURA (bg_gang.svg)
# Khas Indonesia: Warung Kelontong Madura 24 Jam dengan rak bensin eceran,
# tabung gas melon bertumpuk, rumah petak, gerobak bakso, dan jemuran gang.
# 1920x1080 seamless loop (y=840 trotoar, y=880 aspal gang)
# ==============================================================================
def get_gang_bg_svg():
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="100%" height="100%" preserveAspectRatio="none">
      <!-- 1. LANGIT SENJA / MALAM GANG (Deep Violet Midnight) -->
      <rect x="0" y="0" width="1920" height="840" fill="#18182B"/>

      <!-- Bintang-Bintang Malam -->
      <g fill="#F8FAFC">
        <rect x="180" y="70" width="4" height="4"/>
        <rect x="360" y="120" width="5" height="5"/>
        <rect x="620" y="80" width="4" height="4"/>
        <rect x="850" y="140" width="5" height="5"/>
        <rect x="1100" y="65" width="4" height="4"/>
        <rect x="1340" y="110" width="5" height="5"/>
        <rect x="1620" y="75" width="4" height="4"/>
        <rect x="1820" y="130" width="4" height="4"/>
      </g>

      <!-- Bulan Sabit Kuning -->
      <path d="M1520,110 A40,40 0 1 0 1560,170 A30,30 0 1 1 1520,110 Z" fill="#FACC15" stroke="#0F172A" stroke-width="3"/>

      <!-- 2. SILUET ATAP RUMAH PADAT PERKAMPUNGAN -->
      <path d="M0,640 
               L60,560 L140,560 L180,640 
               L240,540 L360,540 L400,640 
               L460,580 L560,580 L620,640 
               L700,530 L820,530 L880,640 
               L940,570 L1040,570 L1100,640 
               L1180,540 L1300,540 L1360,640 
               L1440,580 L1540,580 L1600,640 
               L1680,530 L1800,530 L1860,640 
               L1920,640 L1920,840 L0,840 Z" fill="#24243B"/>

      <!-- 3. BANGUNAN GANG & WARUNG MADURA -->

      <!-- RUMAH PETAK GANG 1 (x: 40 - 440) -->
      <g id="gangHouse1">
        <!-- Dinding bata & seng -->
        <rect x="60" y="520" width="360" height="320" fill="#78716C" stroke="#0F172A" stroke-width="4"/>
        <polygon points="40,520 240,440 440,520" fill="#A8A29E" stroke="#0F172A" stroke-width="5"/>
        <!-- Pola Garis Seng Atap -->
        <line x1="100" y1="520" x2="240" y2="440" stroke="#0F172A" stroke-width="2"/>
        <line x1="160" y1="520" x2="240" y2="440" stroke="#0F172A" stroke-width="2"/>
        <line x1="320" y1="520" x2="240" y2="440" stroke="#0F172A" stroke-width="2"/>
        <line x1="380" y1="520" x2="240" y2="440" stroke="#0F172A" stroke-width="2"/>

        <!-- Jendela Kayu dengan Teralis -->
        <rect x="90" y="580" width="80" height="80" fill="#FEF08A" stroke="#0F172A" stroke-width="4"/>
        <line x1="110" y1="580" x2="110" y2="660" stroke="#0F172A" stroke-width="3"/>
        <line x1="130" y1="580" x2="130" y2="660" stroke="#0F172A" stroke-width="3"/>
        <line x1="150" y1="580" x2="150" y2="660" stroke="#0F172A" stroke-width="3"/>

        <!-- Pintu Rumah Triplek -->
        <rect x="250" y="660" width="60" height="180" fill="#57534E" stroke="#0F172A" stroke-width="4"/>
      </g>

      <!-- GEROBAK BAKSO PARKIR DI GANG (x: 350 - 490) -->
      <g id="gerobakBakso">
        <!-- Roda Gerobak -->
        <circle cx="390" cy="815" r="24" fill="#E2E8F0" stroke="#0F172A" stroke-width="4"/>
        <circle cx="390" cy="815" r="6" fill="#0F172A"/>
        <line x1="366" y1="815" x2="414" y2="815" stroke="#0F172A" stroke-width="2"/>
        <line x1="390" y1="791" x2="390" y2="839" stroke="#0F172A" stroke-width="2"/>

        <!-- Kaki Penyangga -->
        <line x1="470" y1="780" x2="470" y2="838" stroke="#0F172A" stroke-width="5"/>

        <!-- Badan Gerobak Kayu Cokelat -->
        <rect x="360" y="700" width="125" height="90" fill="#B45309" stroke="#0F172A" stroke-width="4"/>
        <!-- Etalase Kaca Gerobak -->
        <rect x="375" y="630" width="95" height="70" fill="#E0F2FE" stroke="#0F172A" stroke-width="3"/>
        <!-- Panci Dandang Bakso Stainless -->
        <rect x="390" y="650" width="30" height="45" rx="3" fill="#94A3B8" stroke="#0F172A" stroke-width="2"/>
        <ellipse cx="405" cy="650" rx="15" ry="4" fill="#CBD5E1" stroke="#0F172A" stroke-width="2"/>
        <!-- Tulisan Bakso -->
        <text x="422" y="755" font-family="'Bungee', sans-serif" font-weight="900" font-size="11" fill="#FEF08A" text-anchor="middle">BAKSO</text>
      </g>

      <!-- WARUNG MADURA 24 JAM (x: 540 - 1080) - Super Ikonik! -->
      <g id="warungMadura">
        <!-- Bangunan Warung -->
        <rect x="580" y="500" width="460" height="340" fill="#3B82F6" stroke="#0F172A" stroke-width="5"/>
        <!-- Kanopi Garis-Garis Merah Putih Khas Warung -->
        <polygon points="550,500 1070,500 1050,560 570,560" fill="#EF4444" stroke="#0F172A" stroke-width="4"/>
        <polygon points="610,500 650,500 640,560 600,560" fill="#FFFFFF"/>
        <polygon points="690,500 730,500 720,560 680,560" fill="#FFFFFF"/>
        <polygon points="770,500 810,500 800,560 760,560" fill="#FFFFFF"/>
        <polygon points="850,500 890,500 880,560 840,560" fill="#FFFFFF"/>
        <polygon points="930,500 970,500 960,560 920,560" fill="#FFFFFF"/>
        <polygon points="1010,500 1050,500 1040,560 1000,560" fill="#FFFFFF"/>

        <!-- Spanduk Plang: WARUNG MADURA 24 JAM -->
        <rect x="620" y="575" width="370" height="45" rx="5" fill="#FACC15" stroke="#0F172A" stroke-width="4"/>
        <text x="805" y="605" font-family="'Bungee', Impact, sans-serif" font-weight="900" font-size="16" fill="#DC2626" text-anchor="middle">WARUNG MADURA 24 JAM</text>

        <!-- Etalase Kaca Penuh Barang Dagangan -->
        <rect x="610" y="640" width="280" height="150" fill="#FEF08A" stroke="#0F172A" stroke-width="4"/>
        <!-- Rak-rak isi mie instan, sabun, makanan ringan -->
        <line x1="610" y1="680" x2="890" y2="680" stroke="#0F172A" stroke-width="3"/>
        <line x1="610" y1="720" x2="890" y2="720" stroke="#0F172A" stroke-width="3"/>
        <line x1="610" y1="760" x2="890" y2="760" stroke="#0F172A" stroke-width="3"/>
        <!-- Rentengan Kopi Sachet Gantung -->
        <g stroke="#0F172A" stroke-width="2">
          <rect x="630" y="650" width="12" height="18" fill="#DC2626"/>
          <rect x="630" y="670" width="12" height="18" fill="#16A34A"/>
          <rect x="650" y="650" width="12" height="18" fill="#F59E0B"/>
          <rect x="650" y="670" width="12" height="18" fill="#2563EB"/>
        </g>

        <!-- PINTU MASUK WARUNG DIBUKA DENGAN TIRAI -->
        <rect x="910" y="640" width="100" height="200" fill="#1E3A8A" stroke="#0F172A" stroke-width="4"/>

        <!-- RAK BENSIN ECERAN BOTOL KACA DEPAN WARUNG (Super Ikonik!) -->
        <rect x="520" y="710" width="65" height="130" fill="#E2E8F0" stroke="#0F172A" stroke-width="3"/>
        <!-- Rak Besi Tingkat -->
        <line x1="520" y1="750" x2="585" y2="750" stroke="#0F172A" stroke-width="3"/>
        <line x1="520" y1="795" x2="585" y2="795" stroke="#0F172A" stroke-width="3"/>
        <!-- Botol Kaca Isi Bensin Biru Pertamax / Kuning Pertalite -->
        <rect x="526" y="720" width="12" height="26" rx="2" fill="#38BDF8" stroke="#0F172A" stroke-width="1.5"/>
        <rect x="544" y="720" width="12" height="26" rx="2" fill="#FACC15" stroke="#0F172A" stroke-width="1.5"/>
        <rect x="562" y="720" width="12" height="26" rx="2" fill="#38BDF8" stroke="#0F172A" stroke-width="1.5"/>

        <rect x="526" y="765" width="12" height="26" rx="2" fill="#FACC15" stroke="#0F172A" stroke-width="1.5"/>
        <rect x="544" y="765" width="12" height="26" rx="2" fill="#38BDF8" stroke="#0F172A" stroke-width="1.5"/>
        <rect x="562" y="765" width="12" height="26" rx="2" fill="#FACC15" stroke="#0F172A" stroke-width="1.5"/>
      </g>

      <!-- RUMAH KONTRAKAN PINTU DERET (x: 1140 - 1580) -->
      <g id="kontrakan">
        <rect x="1170" y="520" width="380" height="320" fill="#047857" stroke="#0F172A" stroke-width="4"/>
        <polygon points="1140,520 1360,450 1580,520" fill="#B45309" stroke="#0F172A" stroke-width="5"/>
        <!-- Pintu 1 -->
        <rect x="1210" y="650" width="60" height="190" fill="#78350F" stroke="#0F172A" stroke-width="3"/>
        <rect x="1230" y="580" width="40" height="45" fill="#FEF08A" stroke="#0F172A" stroke-width="3"/>
        <!-- Pintu 2 -->
        <rect x="1330" y="650" width="60" height="190" fill="#78350F" stroke="#0F172A" stroke-width="3"/>
        <rect x="1350" y="580" width="40" height="45" fill="#FEF08A" stroke="#0F172A" stroke-width="3"/>
        <!-- Pintu 3 -->
        <rect x="1450" y="650" width="60" height="190" fill="#78350F" stroke="#0F172A" stroke-width="3"/>
        <rect x="1470" y="580" width="40" height="45" fill="#FEF08A" stroke="#0F172A" stroke-width="3"/>
      </g>

      <!-- TEMBOK GRAFITTI GANG (x: 1640 - 1920) -->
      <g id="gangWall">
        <rect x="1660" y="560" width="260" height="280" fill="#4B5563" stroke="#0F172A" stroke-width="4"/>
        <!-- Coretan Grafiti Keren -->
        <text x="1780" y="660" font-family="'Bungee', cursive" font-weight="900" font-size="28" fill="#EC4899" stroke="#0F172A" stroke-width="3" text-anchor="middle" transform="rotate(-6 1780 660)">GANG 03</text>
      </g>

      <!-- 4. TIANG LISTRIK BANYAK KABEL KUSUT GANG (Seamless) -->
      <g id="gangPoles">
        <!-- Tiang Listrik di x=480 dan x=1620 -->
        <rect x="475" y="300" width="16" height="540" fill="#475569" stroke="#0F172A" stroke-width="3"/>
        <rect x="450" y="330" width="66" height="12" fill="#1E293B" stroke="#0F172A" stroke-width="2"/>
        <!-- Lampu Bohlam Gantung Gang -->
        <path d="M470,360 L440,400" stroke="#0F172A" stroke-width="3"/>
        <circle cx="440" cy="405" r="10" fill="#FEF08A" stroke="#0F172A" stroke-width="2"/>

        <rect x="1615" y="300" width="16" height="540" fill="#475569" stroke="#0F172A" stroke-width="3"/>
        <rect x="1590" y="330" width="66" height="12" fill="#1E293B" stroke="#0F172A" stroke-width="2"/>

        <!-- Jalinan Kabel Melengkung Seamless -->
        <path d="M0,360 Q230,440 460,330" stroke="#0F172A" stroke-width="4" fill="none"/>
        <path d="M0,390 Q230,470 475,330" stroke="#0F172A" stroke-width="3.5" fill="none"/>
        <path d="M485,330 Q1050,470 1600,330" stroke="#0F172A" stroke-width="4" fill="none"/>
        <path d="M495,330 Q1050,500 1615,330" stroke="#0F172A" stroke-width="3.5" fill="none"/>
        <path d="M1625,330 Q1770,420 1920,360" stroke="#0F172A" stroke-width="4" fill="none"/>
        <path d="M1635,330 Q1770,450 1920,390" stroke="#0F172A" stroke-width="3.5" fill="none"/>
      </g>

      <!-- 5. TROTOAR GANG PADAT (y: 840 - 880) -->
      <rect x="0" y="840" width="1920" height="40" fill="#52525B" stroke="#0F172A" stroke-width="3"/>
      <g stroke="#27272A" stroke-width="3">
        <path d="M60,840 L60,880 M120,840 L120,880 M180,840 L180,880 M240,840 L240,880 
                 M300,840 L300,880 M360,840 L360,880 M420,840 L420,880 M480,840 L480,880 
                 M540,840 L540,880 M600,840 L600,880 M660,840 L660,880 M720,840 L720,880 
                 M780,840 L780,880 M840,840 L840,880 M900,840 L900,880 M960,840 L960,880 
                 M1020,840 L1020,880 M1080,840 L1080,880 M1140,840 L1140,880 M1200,840 L1200,880 
                 M1260,840 L1260,880 M1320,840 L1320,880 M1380,840 L1380,880 M1440,840 L1440,880 
                 M1500,840 L1500,880 M1560,840 L1560,880 M1620,840 L1620,880 M1680,840 L1680,880 
                 M1740,840 L1740,880 M1800,840 L1800,880 M1860,840 L1860,880 M1920,840 L1920,880"/>
      </g>

      <!-- 6. JALAN ASPAL GANG DENGAN POLISI TIDUR GARIS KUNING (y: 880 - 1080) -->
      <rect x="0" y="880" width="1920" height="200" fill="#18181B" stroke="#0F172A" stroke-width="4"/>

      <!-- Garis Polisi Tidur Kuning Hitam Khas Gang Perkampungan -->
      <g stroke="#FACC15" stroke-width="12" stroke-linecap="round">
        <line x1="40" y1="975" x2="160" y2="975"/>
        <line x1="360" y1="975" x2="480" y2="975"/>
        <line x1="680" y1="975" x2="800" y2="975"/>
        <line x1="1000" y1="975" x2="1120" y2="975"/>
        <line x1="1320" y1="975" x2="1440" y2="975"/>
        <line x1="1640" y1="975" x2="1760" y2="975"/>
      </g>
    </svg>"""

# ==============================================================================
# BACKGROUND 3: JALAN RAYA PERKOTAAN & JEMBATAN LAYANG (bg_kota.svg)
# Kabur ke jalan protokol kota: Gedung bertingkat, lampu neon, flyover beton,
# baliho reklame, dan lampu jalan merkuri.
# 1920x1080 seamless loop (y=840 trotoar, y=880 aspal)
# ==============================================================================
def get_kota_bg_svg():
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="100%" height="100%" preserveAspectRatio="none">
      <!-- 1. LANGIT PERKOTAAN MALAM (Deep Navy City Sky) -->
      <rect x="0" y="0" width="1920" height="840" fill="#0B132B"/>

      <!-- Bulan Penuh Bersinar Terang -->
      <circle cx="1600" cy="140" r="50" fill="#FEF08A" stroke="#CA8A04" stroke-width="4"/>

      <!-- 2. SILUET GEDUNG-GEDUNG PENCAKAR LANGIT (Skyscrapers di Kejauhan) -->
      <g fill="#1C2541" stroke="#0F172A" stroke-width="3">
        <!-- Tower 1 -->
        <rect x="80" y="320" width="130" height="520"/>
        <!-- Tower 2 (Tower Antena) -->
        <rect x="260" y="240" width="150" height="600"/>
        <line x1="335" y1="240" x2="335" y2="160" stroke="#EF4444" stroke-width="4"/>
        <circle cx="335" cy="155" r="5" fill="#EF4444"/>

        <!-- Tower 3 -->
        <rect x="480" y="380" width="120" height="460"/>
        <!-- Tower 4 (Piramida Atap) -->
        <rect x="660" y="280" width="160" height="560"/>
        <polygon points="660,280 740,210 820,280" fill="#1C2541"/>

        <!-- Tower 5 -->
        <rect x="900" y="340" width="140" height="500"/>
        <!-- Tower 6 -->
        <rect x="1100" y="250" width="170" height="590"/>
        <!-- Tower 7 -->
        <rect x="1340" y="360" width="130" height="480"/>
        <!-- Tower 8 -->
        <rect x="1540" y="270" width="150" height="570"/>
        <!-- Tower 9 -->
        <rect x="1750" y="330" width="140" height="510"/>
      </g>

      <!-- Lampu-Lampu Jendela Gedung Bertingkat Warna-Warni -->
      <g fill="#FDE047">
        <rect x="110" y="360" width="12" height="18"/>
        <rect x="140" y="360" width="12" height="18"/>
        <rect x="110" y="420" width="12" height="18"/>
        <rect x="170" y="420" width="12" height="18"/>
        <rect x="140" y="480" width="12" height="18"/>

        <rect x="290" y="280" width="14" height="20" fill="#38BDF8"/>
        <rect x="340" y="280" width="14" height="20" fill="#38BDF8"/>
        <rect x="290" y="340" width="14" height="20"/>
        <rect x="370" y="340" width="14" height="20"/>

        <rect x="690" y="320" width="16" height="22"/>
        <rect x="740" y="320" width="16" height="22" fill="#F43F5E"/>
        <rect x="790" y="320" width="16" height="22"/>
        <rect x="720" y="380" width="16" height="22"/>
        <rect x="760" y="380" width="16" height="22" fill="#38BDF8"/>

        <rect x="1130" y="300" width="14" height="20"/>
        <rect x="1180" y="300" width="14" height="20" fill="#38BDF8"/>
        <rect x="1230" y="300" width="14" height="20"/>
        <rect x="1150" y="360" width="14" height="20" fill="#F43F5E"/>
        <rect x="1200" y="360" width="14" height="20"/>
      </g>

      <!-- 3. JALAN LAYANG / FLYOVER BETON KOTA (Tingkat Tengah) -->
      <g id="flyover">
        <!-- Pilar Beton Raksasa -->
        <rect x="220" y="620" width="55" height="220" fill="#475569" stroke="#0F172A" stroke-width="4"/>
        <rect x="820" y="620" width="55" height="220" fill="#475569" stroke="#0F172A" stroke-width="4"/>
        <rect x="1420" y="620" width="55" height="220" fill="#475569" stroke="#0F172A" stroke-width="4"/>

        <!-- Lintasan Jembatan Layang Beton Membentang Horizontal Penuh -->
        <rect x="0" y="580" width="1920" height="50" fill="#64748B" stroke="#0F172A" stroke-width="5"/>
        <rect x="0" y="565" width="1920" height="15" fill="#94A3B8" stroke="#0F172A" stroke-width="3"/>
        <!-- Lampu Mobil Bergerak di Flyover (Merah & Putih) -->
        <line x1="140" y1="572" x2="220" y2="572" stroke="#EF4444" stroke-width="4"/>
        <line x1="380" y1="572" x2="480" y2="572" stroke="#EF4444" stroke-width="4"/>
        <line x1="720" y1="572" x2="840" y2="572" stroke="#FDE047" stroke-width="4"/>
        <line x1="1200" y1="572" x2="1320" y2="572" stroke="#EF4444" stroke-width="4"/>
        <line x1="1600" y1="572" x2="1740" y2="572" stroke="#FDE047" stroke-width="4"/>
      </g>

      <!-- PAPAN BALIHO REKLAME BESAR KOTA (x: 480 - 780) -->
      <g id="billboard">
        <rect x="520" y="420" width="22" height="160" fill="#334155" stroke="#0F172A" stroke-width="3"/>
        <rect x="700" y="420" width="22" height="160" fill="#334155" stroke="#0F172A" stroke-width="3"/>
        <!-- Papan Neon Iklan -->
        <rect x="480" y="320" width="280" height="110" rx="6" fill="#1E1B4B" stroke="#0F172A" stroke-width="4"/>
        <rect x="490" y="330" width="260" height="90" rx="4" fill="#4338CA"/>
        <text x="620" y="375" font-family="'Bungee', sans-serif" font-weight="900" font-size="20" fill="#FDE047" text-anchor="middle">KOTA METRO</text>
        <text x="620" y="405" font-family="'Inter', sans-serif" font-weight="800" font-size="12" fill="#38BDF8" text-anchor="middle">JALAN PROTOKOL KM 12</text>
      </g>

      <!-- DERETAN LAMPU JALAN MERKURI TINGGI (x: 350, 950, 1550) -->
      <g id="cityLights">
        <!-- Lampu 1 -->
        <path d="M340,840 L340,480 Q340,430 380,430 L410,430" stroke="#334155" stroke-width="12" fill="none"/>
        <polygon points="400,435 425,435 435,450 395,450" fill="#F8FAFC" stroke="#0F172A" stroke-width="2"/>
        <ellipse cx="415" cy="452" rx="14" ry="6" fill="#FEF08A"/>

        <!-- Lampu 2 -->
        <path d="M960,840 L960,480 Q960,430 1000,430 L1030,430" stroke="#334155" stroke-width="12" fill="none"/>
        <polygon points="1020,435 1045,435 1055,450 1015,450" fill="#F8FAFC" stroke="#0F172A" stroke-width="2"/>
        <ellipse cx="1035" cy="452" rx="14" ry="6" fill="#FEF08A"/>

        <!-- Lampu 3 -->
        <path d="M1560,840 L1560,480 Q1560,430 1600,430 L1630,430" stroke="#334155" stroke-width="12" fill="none"/>
        <polygon points="1620,435 1645,435 1655,450 1615,450" fill="#F8FAFC" stroke="#0F172A" stroke-width="2"/>
        <ellipse cx="1635" cy="452" rx="14" ry="6" fill="#FEF08A"/>
      </g>

      <!-- 4. TROTOAR JALAN PROTOKOL KOTA (y: 840 - 880) -->
      <rect x="0" y="840" width="1920" height="40" fill="#475569" stroke="#0F172A" stroke-width="3"/>
      <!-- Kerb Pembatas Jalan Hitam-Kuning Khas Jalan Protokol -->
      <g stroke="#0F172A" stroke-width="3">
        <line x1="0" y1="844" x2="1920" y2="844"/>
      </g>

      <!-- 5. ASPAL JALAN RAYA BESAR 4 LAJUR (y: 880 - 1080) -->
      <rect x="0" y="880" width="1920" height="200" fill="#0F172A"/>

      <!-- MARKA GARIS PUTIH JALAN RAYA (Seamless 320px period) -->
      <g stroke="#FFFFFF" stroke-width="16" stroke-linecap="round">
        <line x1="40" y1="975" x2="160" y2="975"/>
        <line x1="360" y1="975" x2="480" y2="975"/>
        <line x1="680" y1="975" x2="800" y2="975"/>
        <line x1="1000" y1="975" x2="1120" y2="975"/>
        <line x1="1320" y1="975" x2="1440" y2="975"/>
        <line x1="1640" y1="975" x2="1760" y2="975"/>
      </g>
    </svg>"""

if __name__ == "__main__":
    base_dir = r"d:\SEMARANG\SEMESTER 1\Pemrograman I\PROJECT GAME\game\images\background"
    create_svg(os.path.join(base_dir, "bg_gang.svg"), get_gang_bg_svg())
    create_svg(os.path.join(base_dir, "bg_kota.svg"), get_kota_bg_svg())
    print("NEW BACKGROUNDS CREATED!")
