import os

def create_svg(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content.strip())
    print(f"Generated authentic asset: {path}")

# ==============================================================================
# GAYA VISUAL: AUTHENTIC 2D CARTOON ARCADE (BUKAN AI GENERIK)
# Ciri khas:
# - Garis outline tegas (bold clean stroke 2.5px - 3.5px)
# - Warna cel-shading solid berkarakter (tanpa gradien blur aneh khas AI)
# - Desain proporsional, ekspresif, dan berkarakter khas game 2D platformer
# ==============================================================================

# ------------------------------------------------------------------------------
# 1. KARAKTER MALING (THIEF)
# ------------------------------------------------------------------------------
def get_thief_svg(pose="run1"):
    # Common outline color
    O = "#18181B" # Dark zinc/black outline

    if pose == "run1":
        # Langkah lari 1: Kaki kiri melangkah jauh ke depan, kaki kanan dorong ke belakang
        body = f"""
        <g id="thief-run1">
          <!-- Karung Goni Jarahan (di punggung) -->
          <g transform="translate(14, 18)">
            <ellipse cx="24" cy="28" rx="22" ry="24" fill="#C28448" stroke="{O}" stroke-width="3"/>
            <!-- Lipatan karung & bayangan cel-shaded -->
            <path d="M10,24 Q24,36 38,24" stroke="#8E5323" stroke-width="3" fill="none"/>
            <path d="M14,36 Q26,44 34,36" stroke="#8E5323" stroke-width="3" fill="none"/>
            <!-- Tali ikatan atas -->
            <path d="M36,10 L46,6 L42,16 Z" fill="#9E612C" stroke="{O}" stroke-width="2.5"/>
            <!-- Lambang Rp Emas -->
            <rect x="14" y="22" width="20" height="15" rx="3" fill="#FACC15" stroke="{O}" stroke-width="2"/>
            <text x="24" y="34" font-family="'Bungee', Impact, sans-serif" font-weight="900" font-size="12" fill="{O}" text-anchor="middle">Rp</text>
          </g>

          <!-- Tangan Kiri (Pegang tali karung) -->
          <path d="M52,48 L40,38" stroke="{O}" stroke-width="8" stroke-linecap="round"/>
          <circle cx="38" cy="36" r="5" fill="#27272A" stroke="{O}" stroke-width="2"/>

          <!-- Kaki Kanan (Mendorong di belakang) -->
          <g>
            <path d="M62,74 L78,88 L92,98" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
            <path d="M62,74 L78,88 L92,98" stroke="#3F3F46" stroke-width="7" stroke-linecap="round"/>
            <!-- Sepatu Merah Sneakers -->
            <path d="M88,96 L104,100 L102,108 L86,105 Z" fill="#EF4444" stroke="{O}" stroke-width="2.5"/>
            <line x1="86" y1="105" x2="102" y2="108" stroke="#FFFFFF" stroke-width="3"/>
          </g>

          <!-- Badan (Kaos Belang Garis-Garis Hitam Putih Klasik) -->
          <g>
            <path d="M48,46 L70,48 L66,76 L46,74 Z" fill="#FFFFFF" stroke="{O}" stroke-width="3"/>
            <!-- Garis Hitam Tebal Maling Klasik -->
            <path d="M47,53 L69,55" stroke="{O}" stroke-width="5"/>
            <path d="M47,63 L68,65" stroke="{O}" stroke-width="5"/>
            <!-- Sabuk Kulit Cokelat -->
            <rect x="45" y="72" width="23" height="6" fill="#713F12" stroke="{O}" stroke-width="1.5"/>
            <rect x="53" y="71" width="7" height="8" fill="#FACC15" stroke="{O}" stroke-width="1.5"/>
          </g>

          <!-- Kaki Kiri (Melangkah ke Depan) -->
          <g>
            <path d="M52,74 L38,88 L24,102" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
            <path d="M52,74 L38,88 L24,102" stroke="#27272A" stroke-width="7" stroke-linecap="round"/>
            <!-- Sepatu Kiri -->
            <path d="M18,100 L32,102 L30,110 L14,108 Z" fill="#EF4444" stroke="{O}" stroke-width="2.5"/>
            <line x1="14" y1="108" x2="30" y2="110" stroke="#FFFFFF" stroke-width="3"/>
          </g>

          <!-- Tangan Kanan (Mengayun Lari) -->
          <g>
            <path d="M64,52 L78,60 L86,54" stroke="{O}" stroke-width="8" stroke-linecap="round"/>
            <circle cx="87" cy="53" r="5.5" fill="#27272A" stroke="{O}" stroke-width="2"/>
          </g>

          <!-- Kepala & Wajah Maling -->
          <g>
            <!-- Wajah -->
            <circle cx="62" cy="30" r="13" fill="#FDBA74" stroke="{O}" stroke-width="3"/>
            <!-- Mulut Senyum Seringai Cerdik -->
            <path d="M60,36 Q66,41 71,35" stroke="{O}" stroke-width="2.5" fill="none" stroke-linecap="round"/>
            <path d="M62,37 Q66,39 69,36" stroke="#FFFFFF" stroke-width="2" fill="none"/>
            <!-- Kupluk / Beanie Hitam Klasik -->
            <path d="M49,26 C47,12 75,10 75,25 Z" fill="#18181B"/>
            <rect x="47" y="21" width="30" height="7" rx="2" fill="#3F3F46" stroke="{O}" stroke-width="2"/>
            <!-- Topeng Mata Hitam (Domino Mask Pencuri) -->
            <path d="M50,27 Q62,25 74,27 Q75,33 69,33 Q62,31 55,33 Q49,33 50,27 Z" fill="#18181B" stroke="{O}" stroke-width="1.5"/>
            <!-- Mata Putih Fokus -->
            <ellipse cx="58" cy="29" rx="3.5" ry="3" fill="#FFFFFF"/>
            <ellipse cx="68" cy="29" rx="3.5" ry="3" fill="#FFFFFF"/>
            <circle cx="60" cy="29" r="2" fill="#000000"/>
            <circle cx="70" cy="29" r="2" fill="#000000"/>
            <!-- Keringat Lari Kencang -->
            <path d="M45,24 Q41,29 45,33 Q49,29 45,24 Z" fill="#38BDF8" stroke="{O}" stroke-width="1.2"/>
          </g>
        </g>
        """
    elif pose == "run2":
        # Langkah lari 2: Kaki passing/rapat, karung membal
        body = f"""
        <g id="thief-run2">
          <!-- Karung Goni Naik Membal -->
          <g transform="translate(12, 12)">
            <ellipse cx="24" cy="28" rx="23" ry="24" fill="#C28448" stroke="{O}" stroke-width="3"/>
            <path d="M10,24 Q24,36 38,24" stroke="#8E5323" stroke-width="3" fill="none"/>
            <path d="M36,10 L46,6 L42,16 Z" fill="#9E612C" stroke="{O}" stroke-width="2.5"/>
            <rect x="14" y="22" width="20" height="15" rx="3" fill="#FACC15" stroke="{O}" stroke-width="2"/>
            <text x="24" y="34" font-family="'Bungee', Impact, sans-serif" font-weight="900" font-size="12" fill="{O}" text-anchor="middle">Rp</text>
          </g>

          <!-- Tangan Kiri -->
          <path d="M52,46 L40,36" stroke="{O}" stroke-width="8" stroke-linecap="round"/>
          <circle cx="38" cy="34" r="5" fill="#27272A" stroke="{O}" stroke-width="2"/>

          <!-- Kaki Kanan (Mengangkat ke depan) -->
          <g>
            <path d="M60,72 L68,84 L76,96" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
            <path d="M60,72 L68,84 L76,96" stroke="#3F3F46" stroke-width="7" stroke-linecap="round"/>
            <path d="M72,94 L86,97 L84,105 L70,102 Z" fill="#EF4444" stroke="{O}" stroke-width="2.5"/>
            <line x1="70" y1="102" x2="84" y2="105" stroke="#FFFFFF" stroke-width="3"/>
          </g>

          <!-- Badan -->
          <g>
            <path d="M48,44 L70,46 L66,74 L46,72 Z" fill="#FFFFFF" stroke="{O}" stroke-width="3"/>
            <path d="M47,51 L69,53" stroke="{O}" stroke-width="5"/>
            <path d="M47,61 L68,63" stroke="{O}" stroke-width="5"/>
            <rect x="45" y="70" width="23" height="6" fill="#713F12" stroke="{O}" stroke-width="1.5"/>
            <rect x="53" y="69" width="7" height="8" fill="#FACC15" stroke="{O}" stroke-width="1.5"/>
          </g>

          <!-- Kaki Kiri (Menekuk menapak) -->
          <g>
            <path d="M52,72 L48,84 L44,98" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
            <path d="M52,72 L48,84 L44,98" stroke="#27272A" stroke-width="7" stroke-linecap="round"/>
            <path d="M38,96 L52,98 L50,106 L36,104 Z" fill="#EF4444" stroke="{O}" stroke-width="2.5"/>
            <line x1="36" y1="104" x2="50" y2="106" stroke="#FFFFFF" stroke-width="3"/>
          </g>

          <!-- Tangan Kanan -->
          <g>
            <path d="M64,50 L74,58 L78,66" stroke="{O}" stroke-width="8" stroke-linecap="round"/>
            <circle cx="79" cy="68" r="5.5" fill="#27272A" stroke="{O}" stroke-width="2"/>
          </g>

          <!-- Kepala -->
          <g>
            <circle cx="62" cy="28" r="13" fill="#FDBA74" stroke="{O}" stroke-width="3"/>
            <path d="M60,34 Q66,39 71,33" stroke="{O}" stroke-width="2.5" fill="none" stroke-linecap="round"/>
            <path d="M62,35 Q66,37 69,34" stroke="#FFFFFF" stroke-width="2" fill="none"/>
            <path d="M49,24 C47,10 75,8 75,23 Z" fill="#18181B"/>
            <rect x="47" y="19" width="30" height="7" rx="2" fill="#3F3F46" stroke="{O}" stroke-width="2"/>
            <path d="M50,25 Q62,23 74,25 Q75,31 69,31 Q62,29 55,31 Q49,31 50,25 Z" fill="#18181B" stroke="{O}" stroke-width="1.5"/>
            <ellipse cx="58" cy="27" rx="3.5" ry="3" fill="#FFFFFF"/>
            <ellipse cx="68" cy="27" rx="3.5" ry="3" fill="#FFFFFF"/>
            <circle cx="60" cy="27" r="2" fill="#000000"/>
            <circle cx="70" cy="27" r="2" fill="#000000"/>
          </g>
        </g>
        """
    elif pose == "run3":
        # Langkah lari 3: Kaki kanan melangkah ke depan, kaki kiri dorong ke belakang
        body = f"""
        <g id="thief-run3">
          <!-- Karung Goni -->
          <g transform="translate(14, 16)">
            <ellipse cx="24" cy="28" rx="22" ry="24" fill="#C28448" stroke="{O}" stroke-width="3"/>
            <path d="M10,24 Q24,36 38,24" stroke="#8E5323" stroke-width="3" fill="none"/>
            <path d="M36,10 L46,6 L42,16 Z" fill="#9E612C" stroke="{O}" stroke-width="2.5"/>
            <rect x="14" y="22" width="20" height="15" rx="3" fill="#FACC15" stroke="{O}" stroke-width="2"/>
            <text x="24" y="34" font-family="'Bungee', Impact, sans-serif" font-weight="900" font-size="12" fill="{O}" text-anchor="middle">Rp</text>
          </g>

          <path d="M52,48 L40,38" stroke="{O}" stroke-width="8" stroke-linecap="round"/>
          <circle cx="38" cy="36" r="5" fill="#27272A" stroke="{O}" stroke-width="2"/>

          <!-- Kaki Kiri (Dorong ke belakang) -->
          <g>
            <path d="M52,74 L68,86 L86,96" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
            <path d="M52,74 L68,86 L86,96" stroke="#27272A" stroke-width="7" stroke-linecap="round"/>
            <path d="M82,94 L98,97 L96,105 L80,102 Z" fill="#EF4444" stroke="{O}" stroke-width="2.5"/>
            <line x1="80" y1="102" x2="96" y2="105" stroke="#FFFFFF" stroke-width="3"/>
          </g>

          <!-- Badan -->
          <g>
            <path d="M48,46 L70,48 L66,76 L46,74 Z" fill="#FFFFFF" stroke="{O}" stroke-width="3"/>
            <path d="M47,53 L69,55" stroke="{O}" stroke-width="5"/>
            <path d="M47,63 L68,65" stroke="{O}" stroke-width="5"/>
            <rect x="45" y="72" width="23" height="6" fill="#713F12" stroke="{O}" stroke-width="1.5"/>
            <rect x="53" y="71" width="7" height="8" fill="#FACC15" stroke="{O}" stroke-width="1.5"/>
          </g>

          <!-- Kaki Kanan (Melangkah ke Depan) -->
          <g>
            <path d="M62,74 L50,88 L34,104" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
            <path d="M62,74 L50,88 L34,104" stroke="#3F3F46" stroke-width="7" stroke-linecap="round"/>
            <path d="M28,102 L42,104 L40,112 L24,110 Z" fill="#EF4444" stroke="{O}" stroke-width="2.5"/>
            <line x1="24" y1="110" x2="40" y2="112" stroke="#FFFFFF" stroke-width="3"/>
          </g>

          <!-- Tangan Kanan -->
          <g>
            <path d="M64,52 L78,58 L88,52" stroke="{O}" stroke-width="8" stroke-linecap="round"/>
            <circle cx="89" cy="50" r="5.5" fill="#27272A" stroke="{O}" stroke-width="2"/>
          </g>

          <!-- Kepala -->
          <g>
            <circle cx="62" cy="30" r="13" fill="#FDBA74" stroke="{O}" stroke-width="3"/>
            <path d="M60,36 Q66,41 71,35" stroke="{O}" stroke-width="2.5" fill="none" stroke-linecap="round"/>
            <path d="M62,37 Q66,39 69,36" stroke="#FFFFFF" stroke-width="2" fill="none"/>
            <path d="M49,26 C47,12 75,10 75,25 Z" fill="#18181B"/>
            <rect x="47" y="21" width="30" height="7" rx="2" fill="#3F3F46" stroke="{O}" stroke-width="2"/>
            <path d="M50,27 Q62,25 74,27 Q75,33 69,33 Q62,31 55,33 Q49,33 50,27 Z" fill="#18181B" stroke="{O}" stroke-width="1.5"/>
            <ellipse cx="58" cy="29" rx="3.5" ry="3" fill="#FFFFFF"/>
            <ellipse cx="68" cy="29" rx="3.5" ry="3" fill="#FFFFFF"/>
            <circle cx="60" cy="29" r="2" fill="#000000"/>
            <circle cx="70" cy="29" r="2" fill="#000000"/>
          </g>
        </g>
        """
    elif pose == "jump":
        # Pose Lompat Jauh: Kaki ditekuk ke atas, karung diangkat, badan condong aerodinamis
        body = f"""
        <g id="thief-jump">
          <!-- Karung Terangkat Tinggi -->
          <g transform="translate(10, 6) rotate(-15)">
            <ellipse cx="24" cy="28" rx="23" ry="25" fill="#C28448" stroke="{O}" stroke-width="3"/>
            <path d="M10,24 Q24,36 38,24" stroke="#8E5323" stroke-width="3" fill="none"/>
            <path d="M36,10 L46,6 L42,16 Z" fill="#9E612C" stroke="{O}" stroke-width="2.5"/>
            <rect x="14" y="22" width="20" height="15" rx="3" fill="#FACC15" stroke="{O}" stroke-width="2"/>
            <text x="24" y="34" font-family="'Bungee', Impact, sans-serif" font-weight="900" font-size="12" fill="{O}" text-anchor="middle">Rp</text>
          </g>

          <!-- Tangan Kiri Cengkeram Karung -->
          <path d="M48,42 L36,32" stroke="{O}" stroke-width="8" stroke-linecap="round"/>
          <circle cx="34" cy="30" r="5" fill="#27272A" stroke="{O}" stroke-width="2"/>

          <!-- Kaki Keduanya Ditekuk Tinggi di Udara (Aman Dari Rintangan!) -->
          <g>
            <path d="M48,68 L38,76 L52,82" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
            <path d="M48,68 L38,76 L52,82" stroke="#27272A" stroke-width="7" stroke-linecap="round"/>
            <path d="M48,78 L62,80 L60,88 L46,86 Z" fill="#EF4444" stroke="{O}" stroke-width="2.5"/>
            <line x1="46" y1="86" x2="60" y2="88" stroke="#FFFFFF" stroke-width="2.5"/>
          </g>
          <g>
            <path d="M58,68 L72,74 L84,70" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
            <path d="M58,68 L72,74 L84,70" stroke="#3F3F46" stroke-width="7" stroke-linecap="round"/>
            <path d="M80,68 L94,72 L90,80 L76,76 Z" fill="#EF4444" stroke="{O}" stroke-width="2.5"/>
            <line x1="76" y1="76" x2="90" y2="80" stroke="#FFFFFF" stroke-width="2.5"/>
          </g>

          <!-- Badan Condong Melayang -->
          <g>
            <path d="M46,40 L68,42 L64,72 L44,70 Z" fill="#FFFFFF" stroke="{O}" stroke-width="3"/>
            <path d="M45,47 L67,49" stroke="{O}" stroke-width="5"/>
            <path d="M45,57 L66,59" stroke="{O}" stroke-width="5"/>
            <rect x="43" y="68" width="23" height="6" fill="#713F12" stroke="{O}" stroke-width="1.5"/>
            <rect x="51" y="67" width="7" height="8" fill="#FACC15" stroke="{O}" stroke-width="1.5"/>
          </g>

          <!-- Tangan Kanan Terbentang Seimbang -->
          <g>
            <path d="M62,44 L78,46 L92,38" stroke="{O}" stroke-width="8" stroke-linecap="round"/>
            <circle cx="94" cy="36" r="5.5" fill="#27272A" stroke="{O}" stroke-width="2"/>
          </g>

          <!-- Kepala Ekspresi Tegang Semangat -->
          <g>
            <circle cx="60" cy="24" r="13" fill="#FDBA74" stroke="{O}" stroke-width="3"/>
            <!-- Mulut Berteriak -->
            <ellipse cx="64" cy="30" rx="4" ry="3" fill="#7F1D1D" stroke="{O}" stroke-width="1.5"/>
            <path d="M47,20 C45,6 73,4 73,19 Z" fill="#18181B"/>
            <rect x="45" y="15" width="30" height="7" rx="2" fill="#3F3F46" stroke="{O}" stroke-width="2"/>
            <path d="M48,21 Q60,19 72,21 Q73,27 67,27 Q60,25 53,27 Q47,27 48,21 Z" fill="#18181B" stroke="{O}" stroke-width="1.5"/>
            <ellipse cx="56" cy="23" rx="3.5" ry="3" fill="#FFFFFF"/>
            <ellipse cx="66" cy="23" rx="3.5" ry="3" fill="#FFFFFF"/>
            <circle cx="58" cy="23" r="2" fill="#000000"/>
            <circle cx="68" cy="23" r="2" fill="#000000"/>
          </g>
        </g>
        """
    elif pose == "slide":
        # Pose Sliding: Rendah horizontal di aspal
        body = f"""
        <g id="thief-slide">
          <!-- Debu gesekan aspal -->
          <ellipse cx="40" cy="112" rx="18" ry="4" fill="#E4E4E7"/>
          <ellipse cx="75" cy="113" rx="24" ry="4" fill="#A1A1AA"/>

          <!-- Karung Menyeret Rendah -->
          <g transform="translate(12, 65)">
            <ellipse cx="20" cy="18" rx="18" ry="15" fill="#C28448" stroke="{O}" stroke-width="2.5"/>
            <rect x="12" y="12" width="16" height="12" rx="2" fill="#FACC15" stroke="{O}" stroke-width="1.5"/>
            <text x="20" y="21" font-family="'Bungee', sans-serif" font-weight="900" font-size="9" fill="{O}" text-anchor="middle">Rp</text>
          </g>

          <!-- Badan Horisontal -->
          <g transform="translate(24, 35) rotate(15)">
            <path d="M28,48 L54,50 L50,72 L26,70 Z" fill="#FFFFFF" stroke="{O}" stroke-width="2.5"/>
            <path d="M27,54 L53,56" stroke="{O}" stroke-width="4"/>
            <path d="M27,62 L52,64" stroke="{O}" stroke-width="4"/>
          </g>

          <!-- Kaki Kiri Lurus ke Belakang -->
          <path d="M36,92 L14,98 L4,104" stroke="{O}" stroke-width="9" stroke-linecap="round"/>
          <path d="M36,92 L14,98 L4,104" stroke="#27272A" stroke-width="6" stroke-linecap="round"/>
          <path d="M2,102 L14,105 L12,111 L0,108 Z" fill="#EF4444" stroke="{O}" stroke-width="2"/>

          <!-- Kaki Kanan Meluncur Lurus ke Depan -->
          <path d="M62,94 L92,102 L108,106" stroke="{O}" stroke-width="10" stroke-linecap="round"/>
          <path d="M62,94 L92,102 L108,106" stroke="#3F3F46" stroke-width="7" stroke-linecap="round"/>
          <path d="M106,103 L120,107 L118,113 L104,110 Z" fill="#EF4444" stroke="{O}" stroke-width="2"/>
          <line x1="104" y1="110" x2="118" y2="113" stroke="#FFFFFF" stroke-width="2.5"/>

          <!-- Tangan Menapak di Aspal -->
          <path d="M58,82 L70,98 L80,104" stroke="{O}" stroke-width="7" stroke-linecap="round"/>
          <circle cx="82" cy="106" r="4.5" fill="#27272A" stroke="{O}" stroke-width="1.8"/>

          <!-- Kepala Menunduk Rata -->
          <g transform="translate(42, 60)">
            <circle cx="26" cy="18" r="11" fill="#FDBA74" stroke="{O}" stroke-width="2.5"/>
            <path d="M16,14 C14,4 36,2 37,13 Z" fill="#18181B"/>
            <rect x="14" y="11" width="24" height="5" rx="1.5" fill="#3F3F46" stroke="{O}" stroke-width="1.5"/>
            <path d="M16,15 Q26,13 36,15 Q37,19 33,20 Q26,18 19,20 Z" fill="#18181B" stroke="{O}" stroke-width="1.2"/>
            <ellipse cx="23" cy="17" rx="3" ry="2.5" fill="#FFFFFF"/>
            <ellipse cx="32" cy="17" rx="3" ry="2.5" fill="#FFFFFF"/>
            <circle cx="25" cy="17" r="1.5" fill="#000000"/>
            <circle cx="34" cy="17" r="1.5" fill="#000000"/>
            <!-- Gigi Gemeretak Menunduk -->
            <line x1="23" y1="24" x2="31" y2="23" stroke="#FFFFFF" stroke-width="2.5" stroke-linecap="round"/>
            <line x1="23" y1="24" x2="31" y2="23" stroke="{O}" stroke-width="1" stroke-linecap="round"/>
          </g>
        </g>
        """
    elif pose == "caught":
        # Pose Terjungkal Jatuh Lucu
        body = f"""
        <g id="thief-caught">
          <!-- Karung Terlempar Buka & Koin Berhamburan -->
          <g transform="translate(4, 10) rotate(-35)">
            <ellipse cx="24" cy="28" rx="20" ry="22" fill="#C28448" stroke="{O}" stroke-width="3"/>
            <!-- Koin Berterbangan -->
            <circle cx="14" cy="6" r="5.5" fill="#FACC15" stroke="{O}" stroke-width="2"/>
            <circle cx="32" cy="-2" r="5" fill="#FACC15" stroke="{O}" stroke-width="2"/>
            <circle cx="46" cy="8" r="4.5" fill="#FACC15" stroke="{O}" stroke-width="2"/>
          </g>

          <!-- Bintang-Bintang Pusing Kartun -->
          <g transform="translate(62, 4)">
            <polygon points="10,0 12,6 18,7 13,11 15,17 10,13 5,17 7,11 2,7 8,6" fill="#FACC15" stroke="{O}" stroke-width="1.5"/>
            <polygon points="32,6 34,11 39,12 35,15 36,20 32,17 28,20 29,15 25,12 30,11" fill="#FACC15" stroke="{O}" stroke-width="1.5"/>
          </g>

          <!-- Badan Terjungkal Kebelakang -->
          <g transform="translate(20, 20) rotate(-25)">
            <path d="M44,46 L68,48 L64,78 L42,76 Z" fill="#FFFFFF" stroke="{O}" stroke-width="3"/>
            <path d="M43,53 L67,55" stroke="{O}" stroke-width="5"/>
            <path d="M43,63 L66,65" stroke="{O}" stroke-width="5"/>

            <!-- Tangan Melambai Panik -->
            <path d="M44,48 L26,30 L18,22" stroke="{O}" stroke-width="8" stroke-linecap="round"/>
            <circle cx="16" cy="20" r="5" fill="#27272A" stroke="{O}" stroke-width="2"/>
            <path d="M66,50 L84,36 L94,28" stroke="{O}" stroke-width="8" stroke-linecap="round"/>
            <circle cx="96" cy="26" r="5" fill="#27272A" stroke="{O}" stroke-width="2"/>

            <!-- Kaki Menendang Langit -->
            <path d="M46,76 L34,90 L24,106" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
            <path d="M46,76 L34,90 L24,106" stroke="#27272A" stroke-width="7" stroke-linecap="round"/>
            <path d="M18,104 L32,106 L30,114 L14,112 Z" fill="#EF4444" stroke="{O}" stroke-width="2.5"/>

            <path d="M60,78 L78,88 L94,96" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
            <path d="M60,78 L78,88 L94,96" stroke="#3F3F46" stroke-width="7" stroke-linecap="round"/>
            <path d="M92,94 L106,96 L104,104 L90,102 Z" fill="#EF4444" stroke="{O}" stroke-width="2.5"/>

            <!-- Kepala Kaget & Mata Silang X_X -->
            <circle cx="58" cy="30" r="13" fill="#FDBA74" stroke="{O}" stroke-width="3"/>
            <ellipse cx="60" cy="37" rx="5" ry="4" fill="#7F1D1D" stroke="{O}" stroke-width="1.5"/>
            <!-- Kupluk Melorot -->
            <path d="M44,22 C42,8 68,6 69,21 Z" fill="#18181B"/>
            <rect x="42" y="18" width="28" height="6" rx="2" fill="#3F3F46" stroke="{O}" stroke-width="2"/>
            <!-- Mata Silang X_X Kartun -->
            <path d="M51,27 L57,33 M57,27 L51,33" stroke="{O}" stroke-width="2.5" stroke-linecap="round"/>
            <path d="M62,27 L68,33 M68,27 L62,33" stroke="{O}" stroke-width="2.5" stroke-linecap="round"/>
          </g>
        </g>
        """

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="100%" height="100%">
      {body}
    </svg>"""

# ------------------------------------------------------------------------------
# 2. BACKGROUND KOMPLEK PERUMAHAN INDONESIA (HANDMADE 2D RETRO GAME ART)
# ------------------------------------------------------------------------------
def get_authentic_bg_svg():
    # Width 1920, Height 1080 (Seamless horizontal repeat)
    # Warna solid cel-shaded khas game 2D platformer (retro arcade vibe)
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="100%" height="100%" preserveAspectRatio="none">
      <!-- 1. LANGIT MALAM KOMPLEK (Solid Navy Midnight) -->
      <rect x="0" y="0" width="1920" height="840" fill="#0F172A"/>

      <!-- BINTANG-BINTANG PIXEL / RETRO 2D -->
      <g fill="#F8FAFC">
        <rect x="120" y="80" width="4" height="4"/>
        <rect x="260" y="140" width="6" height="6"/>
        <rect x="420" y="70" width="4" height="4"/>
        <rect x="580" y="120" width="5" height="5"/>
        <rect x="760" y="90" width="6" height="6"/>
        <rect x="940" y="150" width="4" height="4"/>
        <rect x="1120" y="75" width="5" height="5"/>
        <rect x="1300" y="130" width="4" height="4"/>
        <rect x="1520" y="85" width="6" height="6"/>
        <rect x="1740" y="140" width="4" height="4"/>
        <rect x="1860" y="60" width="5" height="5"/>
      </g>

      <!-- BULAN PURNAMA KARTUN DENGAN CRATER -->
      <g transform="translate(1420, 150)">
        <circle cx="0" cy="0" r="60" fill="#FEF08A" stroke="#CA8A04" stroke-width="4"/>
        <circle cx="-16" cy="-12" r="10" fill="#FDE047"/>
        <circle cx="16" cy="18" r="12" fill="#FDE047"/>
        <circle cx="20" cy="-16" r="7" fill="#FDE047"/>
      </g>

      <!-- 2. SILUET ATAP PERUMAHAN JAUH (Dark Blue Silhouette) -->
      <path d="M0,640 
               L80,590 L160,590 L220,640 
               L280,570 L380,570 L440,640 
               L520,600 L620,600 L680,640 
               L760,560 L860,560 L920,640 
               L1000,580 L1100,580 L1160,640 
               L1240,560 L1360,560 L1420,640 
               L1500,590 L1600,590 L1660,640 
               L1740,570 L1840,570 L1900,640 
               L1920,640 L1920,840 L0,840 Z" fill="#1E293B"/>

      <!-- ANTENA TV JADUL INDONESIA DI ATAP -->
      <g stroke="#334155" stroke-width="3">
        <line x1="330" y1="570" x2="330" y2="490"/>
        <line x1="310" y1="510" x2="350" y2="510"/>
        <line x1="315" y1="530" x2="345" y2="530"/>

        <line x1="1050" y1="580" x2="1050" y2="500"/>
        <line x1="1030" y1="520" x2="1070" y2="520"/>
        <line x1="1035" y1="540" x2="1065" y2="540"/>
      </g>

      <!-- 3. RUMAH-RUMAH KOMPLEK (CEL-SHADED DENGAN OUTLINE TEGAS) -->
      
      <!-- RUMAH 1: RUMAH GENTENG TANAH LIAT KLASIK (x: 40 - 480) -->
      <g id="house1">
        <!-- Tembok Rumah Warna Krem Pastel -->
        <rect x="60" y="540" width="380" height="300" fill="#CBD5E1" stroke="#0F172A" stroke-width="4"/>
        <!-- Atap Genteng Merah Bata Segitiga -->
        <polygon points="30,540 250,420 470,540" fill="#DC2626" stroke="#0F172A" stroke-width="5"/>
        <polygon points="50,540 250,420 230,540" fill="#B91C1C"/> <!-- Bayangan Atap -->

        <!-- Jendela Hangat Menyala Kuning -->
        <rect x="90" y="580" width="90" height="90" rx="4" fill="#FDE047" stroke="#0F172A" stroke-width="4"/>
        <line x1="135" y1="580" x2="135" y2="670" stroke="#0F172A" stroke-width="4"/>
        <line x1="90" y1="625" x2="180" y2="625" stroke="#0F172A" stroke-width="4"/>

        <!-- Pintu Rumah Kayu Cokelat -->
        <rect x="250" y="650" width="70" height="190" fill="#92400E" stroke="#0F172A" stroke-width="4"/>
        <circle cx="262" cy="745" r="4" fill="#FACC15" stroke="#0F172A" stroke-width="2"/>

        <!-- Lampu Teras Menyala -->
        <circle cx="285" cy="630" r="12" fill="#FEF08A" stroke="#0F172A" stroke-width="3"/>

        <!-- Jendela Samping -->
        <rect x="350" y="670" width="60" height="80" rx="3" fill="#FDE047" stroke="#0F172A" stroke-width="4"/>
        <line x1="380" y1="670" x2="380" y2="750" stroke="#0F172A" stroke-width="3"/>
      </g>

      <!-- POHON MANGGA PEKARANGAN (x: 480 - 600) -->
      <g id="mangoTree">
        <!-- Batang Kayu Cokelat -->
        <path d="M540,840 Q530,710 510,660" stroke="#78350F" stroke-width="24" stroke-linecap="round" fill="none"/>
        <path d="M540,840 Q530,710 510,660" stroke="#0F172A" stroke-width="32" stroke-linecap="round" fill="none" style="stroke-dasharray:none;"/>
        <path d="M540,840 Q530,710 510,660" stroke="#78350F" stroke-width="24" stroke-linecap="round" fill="none"/>
        <!-- Rimbun Daun Hijau -->
        <circle cx="470" cy="590" r="60" fill="#15803D" stroke="#0F172A" stroke-width="4"/>
        <circle cx="530" cy="560" r="70" fill="#16A34A" stroke="#0F172A" stroke-width="4"/>
        <circle cx="580" cy="610" r="55" fill="#15803D" stroke="#0F172A" stroke-width="4"/>
        <!-- Mangga Menggantung -->
        <ellipse cx="500" cy="610" rx="6" ry="9" fill="#FACC15" stroke="#0F172A" stroke-width="2"/>
        <ellipse cx="560" cy="630" rx="6" ry="9" fill="#EA580C" stroke="#0F172A" stroke-width="2"/>
      </g>

      <!-- RUMAH 2: RUMAH MINIMALIS MODERN KOMPLEK (x: 640 - 1040) -->
      <g id="house2">
        <rect x="660" y="520" width="370" height="320" fill="#E2E8F0" stroke="#0F172A" stroke-width="4"/>
        <!-- Atap Miring Modern Oranye -->
        <polygon points="630,520 1060,440 1060,520" fill="#EA580C" stroke="#0F172A" stroke-width="5"/>
        <!-- Balkon Lantai 2 -->
        <rect x="710" y="550" width="110" height="80" fill="#FDE047" stroke="#0F172A" stroke-width="4"/>
        <line x1="765" y1="550" x2="765" y2="630" stroke="#0F172A" stroke-width="4"/>
        <line x1="710" y1="590" x2="820" y2="590" stroke="#0F172A" stroke-width="4"/>

        <!-- Garasi Mobil / Pintu Besi -->
        <rect x="880" y="650" width="120" height="190" fill="#475569" stroke="#0F172A" stroke-width="4"/>
        <line x1="880" y1="690" x2="1000" y2="690" stroke="#1E293B" stroke-width="3"/>
        <line x1="880" y1="730" x2="1000" y2="730" stroke="#1E293B" stroke-width="3"/>
        <line x1="880" y1="770" x2="1000" y2="770" stroke="#1E293B" stroke-width="3"/>
        <line x1="880" y1="810" x2="1000" y2="810" stroke="#1E293B" stroke-width="3"/>

        <!-- Pintu Masuk -->
        <rect x="720" y="670" width="60" height="170" fill="#78350F" stroke="#0F172A" stroke-width="4"/>
        <!-- Nomor Rumah -->
        <rect x="800" y="680" width="30" height="20" rx="3" fill="#FFFFFF" stroke="#0F172A" stroke-width="2"/>
        <text x="815" y="695" font-family="'Inter', sans-serif" font-weight="900" font-size="12" fill="#0F172A" text-anchor="middle">A-7</text>
      </g>

      <!-- POS RONDA / POS KAMLING RT (x: 1100 - 1380) - Super Khas Indonesia! -->
      <g id="posRonda">
        <!-- Tiang Pos Ronda Kayu -->
        <rect x="1130" y="620" width="18" height="220" fill="#78350F" stroke="#0F172A" stroke-width="4"/>
        <rect x="1330" y="620" width="18" height="220" fill="#78350F" stroke="#0F172A" stroke-width="4"/>
        <!-- Atap Pos Ronda Segitiga Hijau -->
        <polygon points="1090,620 1240,510 1390,620" fill="#15803D" stroke="#0F172A" stroke-width="5"/>
        <!-- Bale-bale Pos Ronda Tempat Duduk Warga -->
        <rect x="1110" y="740" width="260" height="25" fill="#B45309" stroke="#0F172A" stroke-width="4"/>

        <!-- Kentongan Pos Ronda Kayu Tergantung! -->
        <rect x="1230" y="625" width="22" height="55" rx="6" fill="#FBBF24" stroke="#0F172A" stroke-width="3"/>
        <line x1="1241" y1="635" x2="1241" y2="670" stroke="#78350F" stroke-width="4"/>
        <!-- Pemukul Kentongan -->
        <rect x="1225" y="660" width="32" height="6" rx="2" fill="#78350F" stroke="#0F172A" stroke-width="2"/>

        <!-- Papan Nama Pos Kamling RT -->
        <rect x="1165" y="690" width="150" height="35" rx="4" fill="#FFFFFF" stroke="#0F172A" stroke-width="3"/>
        <text x="1240" y="714" font-family="'Bungee', Impact, sans-serif" font-weight="900" font-size="13" fill="#DC2626" text-anchor="middle">POS RONDA RT 05</text>
      </g>

      <!-- RUMAH 3 (x: 1440 - 1880): Rumah Tingkat Klasik Komplek -->
      <g id="house3">
        <rect x="1470" y="500" width="390" height="340" fill="#94A3B8" stroke="#0F172A" stroke-width="4"/>
        <polygon points="1440,500 1665,410 1890,500" fill="#B91C1C" stroke="#0F172A" stroke-width="5"/>

        <!-- Jendela Tingkat -->
        <rect x="1510" y="540" width="80" height="70" fill="#FDE047" stroke="#0F172A" stroke-width="4"/>
        <line x1="1550" y1="540" x2="1550" y2="610" stroke="#0F172A" stroke-width="3"/>

        <rect x="1740" y="540" width="80" height="70" fill="#FDE047" stroke="#0F172A" stroke-width="4"/>
        <line x1="1780" y1="540" x2="1780" y2="610" stroke="#0F172A" stroke-width="3"/>

        <!-- Pagar Besi Teralis Depan Rumah -->
        <g stroke="#0F172A" stroke-width="3">
          <line x1="1450" y1="780" x2="1880" y2="780"/>
          <line x1="1470" y1="750" x2="1470" y2="840"/>
          <line x1="1510" y1="750" x2="1510" y2="840"/>
          <line x1="1550" y1="750" x2="1550" y2="840"/>
          <line x1="1590" y1="750" x2="1590" y2="840"/>
          <line x1="1630" y1="750" x2="1630" y2="840"/>
          <line x1="1670" y1="750" x2="1670" y2="840"/>
          <line x1="1710" y1="750" x2="1710" y2="840"/>
          <line x1="1750" y1="750" x2="1750" y2="840"/>
          <line x1="1790" y1="750" x2="1790" y2="840"/>
          <line x1="1830" y1="750" x2="1830" y2="840"/>
        </g>
      </g>

      <!-- 4. TIANG LISTRIK PLN BETON & KABEL LISTRIK (Seamless Connecting x=0 to x=1920) -->
      <!-- Tiang 1 di x=520, Tiang 2 di x=1540 -->
      <g id="plnPoles">
        <!-- Tiang 1 -->
        <rect x="510" y="300" width="22" height="540" fill="#64748B" stroke="#0F172A" stroke-width="4"/>
        <rect x="470" y="320" width="102" height="14" fill="#334155" stroke="#0F172A" stroke-width="3"/>
        <rect x="480" y="305" width="10" height="15" fill="#F8FAFC" stroke="#0F172A" stroke-width="2"/>
        <rect x="516" y="305" width="10" height="15" fill="#F8FAFC" stroke="#0F172A" stroke-width="2"/>
        <rect x="552" y="305" width="10" height="15" fill="#F8FAFC" stroke="#0F172A" stroke-width="2"/>

        <!-- Tiang 2 -->
        <rect x="1530" y="300" width="22" height="540" fill="#64748B" stroke="#0F172A" stroke-width="4"/>
        <rect x="1490" y="320" width="102" height="14" fill="#334155" stroke="#0F172A" stroke-width="3"/>
        <rect x="1500" y="305" width="10" height="15" fill="#F8FAFC" stroke="#0F172A" stroke-width="2"/>
        <rect x="1536" y="305" width="10" height="15" fill="#F8FAFC" stroke="#0F172A" stroke-width="2"/>
        <rect x="1572" y="305" width="10" height="15" fill="#F8FAFC" stroke="#0F172A" stroke-width="2"/>

        <!-- Kabel Listrik Seamless Melengkung Antar Tiang -->
        <path d="M0,370 Q250,440 485,315" stroke="#0F172A" stroke-width="4" fill="none"/>
        <path d="M0,400 Q250,475 521,315" stroke="#0F172A" stroke-width="4" fill="none"/>

        <path d="M521,315 Q1020,450 1505,315" stroke="#0F172A" stroke-width="4" fill="none"/>
        <path d="M557,315 Q1020,485 1541,315" stroke="#0F172A" stroke-width="4" fill="none"/>

        <path d="M1541,315 Q1730,440 1920,370" stroke="#0F172A" stroke-width="4" fill="none"/>
        <path d="M1577,315 Q1730,475 1920,400" stroke="#0F172A" stroke-width="4" fill="none"/>
      </g>

      <!-- 5. LAMPU JALAN KOMPLEK (STREET LIGHTS) -->
      <!-- Lampu 1 di x=300, Lampu 2 di x=1050 -->
      <g id="streetLamps">
        <path d="M290,840 L290,520 Q290,470 330,470 L360,470" stroke="#1E293B" stroke-width="10" fill="none"/>
        <circle cx="360" cy="480" r="14" fill="#FEF08A" stroke="#0F172A" stroke-width="3"/>

        <path d="M1050,840 L1050,520 Q1050,470 1090,470 L1120,470" stroke="#1E293B" stroke-width="10" fill="none"/>
        <circle cx="1120" cy="480" r="14" fill="#FEF08A" stroke="#0F172A" stroke-width="3"/>
      </g>

      <!-- 6. TROTOAR PAVING BLOCK KOMPLEK (y: 840 - 880) -->
      <rect x="0" y="840" width="1920" height="40" fill="#64748B" stroke="#0F172A" stroke-width="3"/>
      <!-- Sambungan Garis Paving Vertikal Tiap 60px -->
      <g stroke="#334155" stroke-width="3">
        <path d="M60,840 L60,880 M120,840 L120,880 M180,840 L180,880 M240,840 L240,880 
                 M300,840 L300,880 M360,840 L360,880 M420,840 L420,880 M480,840 L480,880 
                 M540,840 L540,880 M600,840 L600,880 M660,840 L660,880 M720,840 L720,880 
                 M780,840 L780,880 M840,840 L840,880 M900,840 L900,880 M960,840 L960,880 
                 M1020,840 L1020,880 M1080,840 L1080,880 M1140,840 L1140,880 M1200,840 L1200,880 
                 M1260,840 L1260,880 M1320,840 L1320,880 M1380,840 L1380,880 M1440,840 L1440,880 
                 M1500,840 L1500,880 M1560,840 L1560,880 M1620,840 L1620,880 M1680,840 L1680,880 
                 M1740,840 L1740,880 M1800,840 L1800,880 M1860,840 L1860,880 M1920,840 L1920,880"/>
      </g>

      <!-- 7. JALAN ASPAL HITAM KOMPLEK (y: 880 - 1080) -->
      <rect x="0" y="880" width="1920" height="200" fill="#18181B" stroke="#0F172A" stroke-width="4"/>

      <!-- GARIS PUTIH PUTUS-PUTUS JALAN RAYA (Seamless 320px period) -->
      <g stroke="#F8FAFC" stroke-width="14" stroke-linecap="round">
        <line x1="40" y1="975" x2="160" y2="975"/>
        <line x1="360" y1="975" x2="480" y2="975"/>
        <line x1="680" y1="975" x2="800" y2="975"/>
        <line x1="1000" y1="975" x2="1120" y2="975"/>
        <line x1="1320" y1="975" x2="1440" y2="975"/>
        <line x1="1640" y1="975" x2="1760" y2="975"/>
      </g>
    </svg>"""
    return svg

# ------------------------------------------------------------------------------
# 3. LOGO / BADGE TERCIDUK (PENGGANTI FOTO DI ATAS YANG KURANG BAGUS)
# ------------------------------------------------------------------------------
def get_busted_badge_svg():
    # Desain Badge Polisi / Comic Game Pop Art yang bersih, tajam, dan gagah
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 160" width="100%" height="100%">
      <!-- Perisai Lencana Emas & Merah -->
      <polygon points="80,8 144,30 144,95 80,152 16,95 16,30" fill="#DC2626" stroke="#0F172A" stroke-width="6"/>
      <polygon points="80,18 134,38 134,90 80,140 26,90 26,38" fill="#EF4444"/>

      <!-- Lampu Sirine Biru & Merah Kelap-Kelip di Atas -->
      <g transform="translate(48, 20)">
        <!-- Dudukan -->
        <rect x="10" y="8" width="44" height="8" rx="2" fill="#1E293B" stroke="#0F172A" stroke-width="2"/>
        <!-- Sirine Merah -->
        <path d="M14,8 C14,0 28,0 28,8 Z" fill="#EF4444" stroke="#0F172A" stroke-width="2"/>
        <!-- Sirine Biru -->
        <path d="M36,8 C36,0 50,0 50,8 Z" fill="#38BDF8" stroke="#0F172A" stroke-width="2"/>
      </g>

      <!-- Ikon Borgol Polisi Emas di Tengah -->
      <g transform="translate(42, 42)">
        <circle cx="20" cy="24" r="14" fill="none" stroke="#FACC15" stroke-width="5"/>
        <circle cx="56" cy="24" r="14" fill="none" stroke="#FACC15" stroke-width="5"/>
        <line x1="34" y1="24" x2="42" y2="24" stroke="#FACC15" stroke-width="6" stroke-linecap="round"/>
        <rect x="17" y="6" width="6" height="6" fill="#FACC15"/>
        <rect x="53" y="6" width="6" height="6" fill="#FACC15"/>
      </g>

      <!-- Pita Banner Kuning Bawah bertuliskan WOY MALING! -->
      <g transform="translate(10, 95)">
        <polygon points="0,15 15,0 125,0 140,15 125,30 15,30" fill="#FACC15" stroke="#0F172A" stroke-width="4"/>
        <text x="70" y="21" font-family="'Bungee', Impact, sans-serif" font-weight="900" font-size="13" fill="#0F172A" text-anchor="middle">WOY MALING!!</text>
      </g>
    </svg>"""

# ------------------------------------------------------------------------------
# 4. SATPAM / HANSIP (AUTHENTIC 2D CARTOON)
# ------------------------------------------------------------------------------
def get_authentic_hansip_svg():
    O = "#0F172A"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 130 130" width="100%" height="100%">
      <!-- Sorot Senter Kuning Tegas Ke Depan -->
      <polygon points="90,64 130,35 130,95 90,70" fill="#FEF08A" opacity="0.65"/>

      <!-- Badan & Gerakan Lari Hansip -->
      <g id="hansip">
        <!-- Tangan Kiri Bawa Pentungan Kayu -->
        <path d="M46,54 L28,42 L16,28" stroke="{O}" stroke-width="9" stroke-linecap="round"/>
        <path d="M46,54 L28,42 L16,28" stroke="#92400E" stroke-width="6" stroke-linecap="round"/>
        <circle cx="30" cy="44" r="5" fill="#78350F" stroke="{O}" stroke-width="2"/>

        <!-- Kaki Kiri -->
        <path d="M50,82 L36,96 L22,112" stroke="{O}" stroke-width="12" stroke-linecap="round"/>
        <path d="M50,82 L36,96 L22,112" stroke="#166534" stroke-width="8" stroke-linecap="round"/>
        <!-- Sepatu Boots Hitam -->
        <path d="M16,110 L30,112 L28,122 L12,120 Z" fill="#18181B" stroke="{O}" stroke-width="2.5"/>

        <!-- Kaki Kanan -->
        <path d="M60,82 L76,94 L90,108" stroke="{O}" stroke-width="12" stroke-linecap="round"/>
        <path d="M60,82 L76,94 L90,108" stroke="#15803D" stroke-width="8" stroke-linecap="round"/>
        <path d="M86,106 L102,110 L100,120 L84,116 Z" fill="#18181B" stroke="{O}" stroke-width="2.5"/>

        <!-- Seragam Hijau Linmas Hansip -->
        <path d="M44,48 L72,50 L68,84 L42,82 Z" fill="#16A34A" stroke="{O}" stroke-width="3"/>
        <rect x="42" y="78" width="27" height="7" fill="#18181B" stroke="{O}" stroke-width="1.5"/>
        <rect x="52" y="77" width="8" height="9" fill="#FACC15" stroke="{O}" stroke-width="1.5"/>

        <!-- Tangan Kanan Megang Senter Sorot -->
        <path d="M66,54 L82,62 L88,66" stroke="{O}" stroke-width="9" stroke-linecap="round"/>
        <!-- Senter Hitam Logam -->
        <rect x="82" y="60" width="18" height="10" rx="2" fill="#334155" stroke="{O}" stroke-width="2"/>
        <polygon points="98,56 104,54 104,76 98,74" fill="#64748B" stroke="{O}" stroke-width="2"/>
        <ellipse cx="104" cy="65" rx="3" ry="10" fill="#FFFFFF"/>

        <!-- Kepala & Topi Linmas Hansip -->
        <circle cx="60" cy="30" r="13" fill="#FDBA74" stroke="{O}" stroke-width="3"/>
        <!-- Kumis Tebal Khas Satpam / Hansip Indonesia -->
        <path d="M52,34 Q60,32 68,34" stroke="{O}" stroke-width="4" stroke-linecap="round"/>
        <ellipse cx="60" cy="38" rx="4" ry="3.5" fill="#7F1D1D" stroke="{O}" stroke-width="1.5"/>
        <!-- Peluit di Mulut -->
        <rect x="63" y="36" width="9" height="4" fill="#E2E8F0" stroke="{O}" stroke-width="1.5"/>
        <circle cx="73" cy="38" r="3" fill="#E2E8F0" stroke="{O}" stroke-width="1.5"/>

        <!-- Topi Dinas Hansip Hijau -->
        <path d="M46,24 C46,11 74,9 74,24 Z" fill="#15803D" stroke="{O}" stroke-width="3"/>
        <polygon points="56,22 84,24 74,27 48,27" fill="#14532D" stroke="{O}" stroke-width="1.5"/>
        <polygon points="60,15 63,19 60,22 57,19" fill="#FACC15" stroke="{O}" stroke-width="1.5"/>

        <!-- Tulisan PRIIIT! Kartun -->
        <text x="82" y="30" font-family="'Bungee', sans-serif" font-weight="900" font-size="11" fill="#DC2626" stroke="#FFFFFF" stroke-width="1.5">PRIIIT!!</text>
      </g>
    </svg>"""

if __name__ == "__main__":
    base_dir = r"d:\SEMARANG\SEMESTER 1\Pemrograman I\PROJECT GAME\game\images"

    # 1. Update Thief Sprites
    create_svg(os.path.join(base_dir, "thief", "run1.svg"), get_thief_svg("run1"))
    create_svg(os.path.join(base_dir, "thief", "run2.svg"), get_thief_svg("run2"))
    create_svg(os.path.join(base_dir, "thief", "run3.svg"), get_thief_svg("run3"))
    create_svg(os.path.join(base_dir, "thief", "run4.svg"), get_thief_svg("run2"))
    create_svg(os.path.join(base_dir, "thief", "jump.svg"), get_thief_svg("jump"))
    create_svg(os.path.join(base_dir, "thief", "slide.svg"), get_thief_svg("slide"))
    create_svg(os.path.join(base_dir, "thief", "caught.svg"), get_thief_svg("caught"))

    # 2. Update Background Komplek
    create_svg(os.path.join(base_dir, "background", "bg_komplek.svg"), get_authentic_bg_svg())

    # 3. Update Busted Badge & Hansip
    create_svg(os.path.join(base_dir, "chaser", "busted.svg"), get_busted_badge_svg())
    create_svg(os.path.join(base_dir, "chaser", "hansip.svg"), get_authentic_hansip_svg())

    print("\nALL AUTHENTIC ASSETS GENERATED!")
