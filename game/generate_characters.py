import os

def create_svg(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content.strip())
    print(f"Generated: {path}")

O = "#18181B"

# ==============================================================================
# KARAKTER 2: MBAH NINJA (Ninja Atap - Kostum Gelap, Ikat Kepala Merah, Koin Emas)
# ==============================================================================
def get_ninja_svg(pose="run1"):
    shirt = "#1E1B4B"   # Deep indigo ninja suit
    trim = "#312E81"
    scarf = "#DC2626"   # Red headband & scarf
    skin = "#FDBA74"
    shoe = "#18181B"

    if pose == "run1":
        body = f"""
        <g id="ninja-run1">
          <!-- Syal Merah Berkibar -->
          <path d="M52,36 Q28,32 10,42 Q26,48 52,42 Z" fill="{scarf}" stroke="{O}" stroke-width="2.5"/>
          <!-- Kantong Gulungan Emas di Punggung -->
          <g transform="translate(20, 26) rotate(-25)">
            <rect x="0" y="0" width="14" height="44" rx="4" fill="#B45309" stroke="{O}" stroke-width="2.5"/>
            <rect x="-2" y="6" width="18" height="6" fill="#FACC15" stroke="{O}" stroke-width="1.5"/>
            <rect x="-2" y="32" width="18" height="6" fill="#FACC15" stroke="{O}" stroke-width="1.5"/>
          </g>
          <!-- Kaki Kanan Belakang -->
          <path d="M62,74 L78,88 L94,96" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
          <path d="M62,74 L78,88 L94,96" stroke="{trim}" stroke-width="7" stroke-linecap="round"/>
          <path d="M90,94 L106,98 L104,106 L88,103 Z" fill="{shoe}" stroke="{O}" stroke-width="2"/>
          <!-- Badan Ninja -->
          <path d="M48,46 L70,48 L66,76 L46,74 Z" fill="{shirt}" stroke="{O}" stroke-width="3"/>
          <path d="M48,50 L68,72 M68,50 L48,72" stroke="{scarf}" stroke-width="3.5"/>
          <rect x="45" y="72" width="23" height="6" fill="{scarf}" stroke="{O}" stroke-width="1.5"/>
          <!-- Kaki Kiri Depan -->
          <path d="M52,74 L38,88 L24,102" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
          <path d="M52,74 L38,88 L24,102" stroke="{shirt}" stroke-width="7" stroke-linecap="round"/>
          <path d="M18,100 L32,102 L30,110 L14,108 Z" fill="{shoe}" stroke="{O}" stroke-width="2"/>
          <!-- Tangan Kanan (Siap Kunai/Sprint) -->
          <path d="M64,52 L82,56 L92,50" stroke="{O}" stroke-width="8" stroke-linecap="round"/>
          <circle cx="93" cy="49" r="5" fill="{shirt}" stroke="{O}" stroke-width="2"/>
          <!-- Kepala Ninja -->
          <circle cx="62" cy="30" r="13" fill="{shirt}" stroke="{O}" stroke-width="3"/>
          <!-- Celah Mata Kulit -->
          <rect x="52" y="24" width="22" height="9" rx="3" fill="{skin}" stroke="{O}" stroke-width="2"/>
          <circle cx="59" cy="28.5" r="2.2" fill="{O}"/>
          <circle cx="69" cy="28.5" r="2.2" fill="{O}"/>
          <!-- Ikat Kepala Merah -->
          <rect x="48" y="18" width="28" height="6" rx="2" fill="{scarf}" stroke="{O}" stroke-width="2"/>
          <rect x="58" y="18.5" width="10" height="5" fill="#CBD5E1" stroke="{O}" stroke-width="1.2"/>
        </g>"""
    elif pose in ("run2", "run4"):
        body = f"""
        <g id="ninja-run2">
          <path d="M52,34 Q26,26 12,34 Q28,42 52,40 Z" fill="{scarf}" stroke="{O}" stroke-width="2.5"/>
          <g transform="translate(20, 22) rotate(-20)">
            <rect x="0" y="0" width="14" height="44" rx="4" fill="#B45309" stroke="{O}" stroke-width="2.5"/>
            <rect x="-2" y="6" width="18" height="6" fill="#FACC15" stroke="{O}" stroke-width="1.5"/>
            <rect x="-2" y="32" width="18" height="6" fill="#FACC15" stroke="{O}" stroke-width="1.5"/>
          </g>
          <path d="M60,72 L68,84 L76,96" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
          <path d="M60,72 L68,84 L76,96" stroke="{trim}" stroke-width="7" stroke-linecap="round"/>
          <path d="M72,94 L86,97 L84,105 L70,102 Z" fill="{shoe}" stroke="{O}" stroke-width="2"/>
          <path d="M48,44 L70,46 L66,74 L46,72 Z" fill="{shirt}" stroke="{O}" stroke-width="3"/>
          <path d="M48,48 L68,70 M68,48 L48,70" stroke="{scarf}" stroke-width="3.5"/>
          <rect x="45" y="70" width="23" height="6" fill="{scarf}" stroke="{O}" stroke-width="1.5"/>
          <path d="M52,72 L48,84 L44,98" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
          <path d="M52,72 L48,84 L44,98" stroke="{shirt}" stroke-width="7" stroke-linecap="round"/>
          <path d="M38,96 L52,98 L50,106 L36,104 Z" fill="{shoe}" stroke="{O}" stroke-width="2"/>
          <path d="M64,50 L74,58 L78,66" stroke="{O}" stroke-width="8" stroke-linecap="round"/>
          <circle cx="79" cy="68" r="5" fill="{shirt}" stroke="{O}" stroke-width="2"/>
          <circle cx="62" cy="28" r="13" fill="{shirt}" stroke="{O}" stroke-width="3"/>
          <rect x="52" y="22" width="22" height="9" rx="3" fill="{skin}" stroke="{O}" stroke-width="2"/>
          <circle cx="59" cy="26.5" r="2.2" fill="{O}"/>
          <circle cx="69" cy="26.5" r="2.2" fill="{O}"/>
          <rect x="48" y="16" width="28" height="6" rx="2" fill="{scarf}" stroke="{O}" stroke-width="2"/>
          <rect x="58" y="16.5" width="10" height="5" fill="#CBD5E1" stroke="{O}" stroke-width="1.2"/>
        </g>"""
    elif pose == "run3":
        body = f"""
        <g id="ninja-run3">
          <path d="M52,36 Q24,38 8,32 Q24,44 52,42 Z" fill="{scarf}" stroke="{O}" stroke-width="2.5"/>
          <g transform="translate(20, 26) rotate(-25)">
            <rect x="0" y="0" width="14" height="44" rx="4" fill="#B45309" stroke="{O}" stroke-width="2.5"/>
            <rect x="-2" y="6" width="18" height="6" fill="#FACC15" stroke="{O}" stroke-width="1.5"/>
            <rect x="-2" y="32" width="18" height="6" fill="#FACC15" stroke="{O}" stroke-width="1.5"/>
          </g>
          <path d="M52,74 L68,86 L86,96" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
          <path d="M52,74 L68,86 L86,96" stroke="{trim}" stroke-width="7" stroke-linecap="round"/>
          <path d="M82,94 L98,97 L96,105 L80,102 Z" fill="{shoe}" stroke="{O}" stroke-width="2"/>
          <path d="M48,46 L70,48 L66,76 L46,74 Z" fill="{shirt}" stroke="{O}" stroke-width="3"/>
          <path d="M48,50 L68,72 M68,50 L48,72" stroke="{scarf}" stroke-width="3.5"/>
          <rect x="45" y="72" width="23" height="6" fill="{scarf}" stroke="{O}" stroke-width="1.5"/>
          <path d="M62,74 L50,88 L34,104" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
          <path d="M62,74 L50,88 L34,104" stroke="{shirt}" stroke-width="7" stroke-linecap="round"/>
          <path d="M28,102 L42,104 L40,112 L24,110 Z" fill="{shoe}" stroke="{O}" stroke-width="2"/>
          <path d="M64,52 L80,58 L90,52" stroke="{O}" stroke-width="8" stroke-linecap="round"/>
          <circle cx="91" cy="50" r="5" fill="{shirt}" stroke="{O}" stroke-width="2"/>
          <circle cx="62" cy="30" r="13" fill="{shirt}" stroke="{O}" stroke-width="3"/>
          <rect x="52" y="24" width="22" height="9" rx="3" fill="{skin}" stroke="{O}" stroke-width="2"/>
          <circle cx="59" cy="28.5" r="2.2" fill="{O}"/>
          <circle cx="69" cy="28.5" r="2.2" fill="{O}"/>
          <rect x="48" y="18" width="28" height="6" rx="2" fill="{scarf}" stroke="{O}" stroke-width="2"/>
          <rect x="58" y="18.5" width="10" height="5" fill="#CBD5E1" stroke="{O}" stroke-width="1.2"/>
        </g>"""
    elif pose == "jump":
        body = f"""
        <g id="ninja-jump">
          <path d="M48,30 Q20,22 6,36 Q24,38 48,36 Z" fill="{scarf}" stroke="{O}" stroke-width="2.5"/>
          <g transform="translate(18, 16) rotate(-32)">
            <rect x="0" y="0" width="14" height="44" rx="4" fill="#B45309" stroke="{O}" stroke-width="2.5"/>
            <rect x="-2" y="6" width="18" height="6" fill="#FACC15" stroke="{O}" stroke-width="1.5"/>
            <rect x="-2" y="32" width="18" height="6" fill="#FACC15" stroke="{O}" stroke-width="1.5"/>
          </g>
          <path d="M48,68 L38,76 L52,82" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
          <path d="M48,68 L38,76 L52,82" stroke="{trim}" stroke-width="7" stroke-linecap="round"/>
          <path d="M48,78 L62,80 L60,88 L46,86 Z" fill="{shoe}" stroke="{O}" stroke-width="2"/>
          <path d="M58,68 L72,74 L84,70" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
          <path d="M58,68 L72,74 L84,70" stroke="{shirt}" stroke-width="7" stroke-linecap="round"/>
          <path d="M80,68 L94,72 L90,80 L76,76 Z" fill="{shoe}" stroke="{O}" stroke-width="2"/>
          <path d="M46,40 L68,42 L64,72 L44,70 Z" fill="{shirt}" stroke="{O}" stroke-width="3"/>
          <path d="M46,44 L66,68 M66,44 L46,68" stroke="{scarf}" stroke-width="3.5"/>
          <rect x="43" y="68" width="23" height="6" fill="{scarf}" stroke="{O}" stroke-width="1.5"/>
          <path d="M62,44 L80,46 L94,38" stroke="{O}" stroke-width="8" stroke-linecap="round"/>
          <circle cx="96" cy="36" r="5" fill="{shirt}" stroke="{O}" stroke-width="2"/>
          <circle cx="60" cy="24" r="13" fill="{shirt}" stroke="{O}" stroke-width="3"/>
          <rect x="50" y="18" width="22" height="9" rx="3" fill="{skin}" stroke="{O}" stroke-width="2"/>
          <circle cx="57" cy="22.5" r="2.2" fill="{O}"/>
          <circle cx="67" cy="22.5" r="2.2" fill="{O}"/>
          <rect x="46" y="12" width="28" height="6" rx="2" fill="{scarf}" stroke="{O}" stroke-width="2"/>
          <rect x="56" y="12.5" width="10" height="5" fill="#CBD5E1" stroke="{O}" stroke-width="1.2"/>
        </g>"""
    elif pose == "slide":
        body = f"""
        <g id="ninja-slide">
          <ellipse cx="40" cy="112" rx="18" ry="4" fill="#E4E4E7"/>
          <ellipse cx="75" cy="113" rx="24" ry="4" fill="#A1A1AA"/>
          <g transform="translate(10, 74) rotate(-80)">
            <rect x="0" y="0" width="12" height="36" rx="3" fill="#B45309" stroke="{O}" stroke-width="2"/>
            <rect x="-1" y="6" width="14" height="5" fill="#FACC15"/>
          </g>
          <g transform="translate(24, 35) rotate(15)">
            <path d="M28,48 L54,50 L50,72 L26,70 Z" fill="{shirt}" stroke="{O}" stroke-width="2.5"/>
            <path d="M28,52 L52,68 M52,52 L28,68" stroke="{scarf}" stroke-width="3"/>
          </g>
          <path d="M36,92 L14,98 L4,104" stroke="{O}" stroke-width="9" stroke-linecap="round"/>
          <path d="M62,94 L92,102 L108,106" stroke="{O}" stroke-width="10" stroke-linecap="round"/>
          <path d="M106,103 L120,107 L118,113 L104,110 Z" fill="{shoe}" stroke="{O}" stroke-width="2"/>
          <g transform="translate(42, 60)">
            <circle cx="26" cy="18" r="11" fill="{shirt}" stroke="{O}" stroke-width="2.5"/>
            <rect x="17" y="13" width="19" height="7" rx="2" fill="{skin}" stroke="{O}" stroke-width="1.5"/>
            <circle cx="24" cy="16.5" r="1.8" fill="{O}"/>
            <circle cx="32" cy="16.5" r="1.8" fill="{O}"/>
            <rect x="14" y="8" width="24" height="5" rx="1.5" fill="{scarf}" stroke="{O}" stroke-width="1.5"/>
          </g>
        </g>"""
    else: # caught
        body = f"""
        <g id="ninja-caught">
          <g transform="translate(62, 4)">
            <polygon points="10,0 12,6 18,7 13,11 15,17 10,13 5,17 7,11 2,7 8,6" fill="#FACC15" stroke="{O}" stroke-width="1.5"/>
            <polygon points="32,6 34,11 39,12 35,15 36,20 32,17 28,20 29,15 25,12 30,11" fill="#FACC15" stroke="{O}" stroke-width="1.5"/>
          </g>
          <g transform="translate(20, 20) rotate(-25)">
            <path d="M44,46 L68,48 L64,78 L42,76 Z" fill="{shirt}" stroke="{O}" stroke-width="3"/>
            <path d="M44,50 L66,74 M66,50 L44,74" stroke="{scarf}" stroke-width="3.5"/>
            <path d="M44,48 L26,30 L18,22" stroke="{O}" stroke-width="8" stroke-linecap="round"/>
            <path d="M66,50 L84,36 L94,28" stroke="{O}" stroke-width="8" stroke-linecap="round"/>
            <path d="M46,76 L34,90 L24,106" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
            <path d="M60,78 L78,88 L94,96" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
            <circle cx="58" cy="30" r="13" fill="{shirt}" stroke="{O}" stroke-width="3"/>
            <rect x="48" y="24" width="22" height="9" rx="3" fill="{skin}" stroke="{O}" stroke-width="2"/>
            <path d="M52,26 L56,30 M56,26 L52,30" stroke="{O}" stroke-width="2"/>
            <path d="M63,26 L67,30 M67,26 L63,30" stroke="{O}" stroke-width="2"/>
            <rect x="44" y="18" width="28" height="6" rx="2" fill="{scarf}" stroke="{O}" stroke-width="2"/>
          </g>
        </g>"""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="100%" height="100%">{body}</svg>'

# ==============================================================================
# KARAKTER 3: OM CYBER / HACKER (Jaket Neon Cyan, Visor Cyber, Tas Tech)
# ==============================================================================
def get_cyber_svg(pose="run1"):
    jacket = "#0EA5E9"
    dark = "#0F172A"
    visor = "#22D3EE"
    skin = "#FDBA74"
    shoe = "#38BDF8"

    if pose == "run1":
        body = f"""
        <g id="cyber-run1">
          <!-- Ransel Server Neon -->
          <g transform="translate(22, 34)">
            <rect x="0" y="0" width="24" height="34" rx="5" fill="#1E293B" stroke="{O}" stroke-width="3"/>
            <rect x="5" y="6" width="14" height="5" rx="2" fill="{visor}"/>
            <rect x="5" y="15" width="14" height="5" rx="2" fill="#A855F7"/>
            <circle cx="12" cy="26" r="3" fill="#4ADE80"/>
          </g>
          <path d="M62,74 L78,88 L92,98" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
          <path d="M62,74 L78,88 L92,98" stroke="#1E293B" stroke-width="7" stroke-linecap="round"/>
          <path d="M88,96 L104,100 L102,108 L86,105 Z" fill="{shoe}" stroke="{O}" stroke-width="2.5"/>
          <path d="M48,46 L70,48 L66,76 L46,74 Z" fill="{dark}" stroke="{O}" stroke-width="3"/>
          <path d="M48,46 L70,48 L67,62 L47,60 Z" fill="{jacket}" stroke="{O}" stroke-width="2"/>
          <rect x="45" y="72" width="23" height="6" fill="{visor}" stroke="{O}" stroke-width="1.5"/>
          <path d="M52,74 L38,88 L24,102" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
          <path d="M52,74 L38,88 L24,102" stroke="#334155" stroke-width="7" stroke-linecap="round"/>
          <path d="M18,100 L32,102 L30,110 L14,108 Z" fill="{shoe}" stroke="{O}" stroke-width="2.5"/>
          <path d="M64,52 L78,60 L86,54" stroke="{jacket}" stroke-width="8" stroke-linecap="round"/>
          <circle cx="87" cy="53" r="5" fill="{dark}" stroke="{O}" stroke-width="2"/>
          <circle cx="62" cy="30" r="13" fill="{skin}" stroke="{O}" stroke-width="3"/>
          <!-- Hoodie Cyber -->
          <path d="M47,28 C46,12 75,11 75,26 L68,20 L54,22 Z" fill="{dark}" stroke="{O}" stroke-width="2.5"/>
          <!-- Visor Kacamata Neon Cyan -->
          <rect x="52" y="24" width="24" height="9" rx="3" fill="{visor}" stroke="{O}" stroke-width="2.5"/>
          <line x1="56" y1="28" x2="72" y2="28" stroke="#FFFFFF" stroke-width="2"/>
          <path d="M60,36 L69,36" stroke="{O}" stroke-width="2.5" stroke-linecap="round"/>
        </g>"""
    elif pose in ("run2", "run4"):
        body = f"""
        <g id="cyber-run2">
          <g transform="translate(22, 30)">
            <rect x="0" y="0" width="24" height="34" rx="5" fill="#1E293B" stroke="{O}" stroke-width="3"/>
            <rect x="5" y="6" width="14" height="5" rx="2" fill="{visor}"/>
            <rect x="5" y="15" width="14" height="5" rx="2" fill="#A855F7"/>
            <circle cx="12" cy="26" r="3" fill="#4ADE80"/>
          </g>
          <path d="M60,72 L68,84 L76,96" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
          <path d="M72,94 L86,97 L84,105 L70,102 Z" fill="{shoe}" stroke="{O}" stroke-width="2.5"/>
          <path d="M48,44 L70,46 L66,74 L46,72 Z" fill="{dark}" stroke="{O}" stroke-width="3"/>
          <path d="M48,44 L70,46 L67,60 L47,58 Z" fill="{jacket}" stroke="{O}" stroke-width="2"/>
          <rect x="45" y="70" width="23" height="6" fill="{visor}" stroke="{O}" stroke-width="1.5"/>
          <path d="M52,72 L48,84 L44,98" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
          <path d="M38,96 L52,98 L50,106 L36,104 Z" fill="{shoe}" stroke="{O}" stroke-width="2.5"/>
          <path d="M64,50 L74,58 L78,66" stroke="{jacket}" stroke-width="8" stroke-linecap="round"/>
          <circle cx="79" cy="68" r="5" fill="{dark}" stroke="{O}" stroke-width="2"/>
          <circle cx="62" cy="28" r="13" fill="{skin}" stroke="{O}" stroke-width="3"/>
          <path d="M47,26 C46,10 75,9 75,24 L68,18 L54,20 Z" fill="{dark}" stroke="{O}" stroke-width="2.5"/>
          <rect x="52" y="22" width="24" height="9" rx="3" fill="{visor}" stroke="{O}" stroke-width="2.5"/>
          <line x1="56" y1="26" x2="72" y2="26" stroke="#FFFFFF" stroke-width="2"/>
        </g>"""
    elif pose == "run3":
        body = f"""
        <g id="cyber-run3">
          <g transform="translate(22, 34)">
            <rect x="0" y="0" width="24" height="34" rx="5" fill="#1E293B" stroke="{O}" stroke-width="3"/>
            <rect x="5" y="6" width="14" height="5" rx="2" fill="{visor}"/>
            <rect x="5" y="15" width="14" height="5" rx="2" fill="#A855F7"/>
            <circle cx="12" cy="26" r="3" fill="#4ADE80"/>
          </g>
          <path d="M52,74 L68,86 L86,96" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
          <path d="M82,94 L98,97 L96,105 L80,102 Z" fill="{shoe}" stroke="{O}" stroke-width="2.5"/>
          <path d="M48,46 L70,48 L66,76 L46,74 Z" fill="{dark}" stroke="{O}" stroke-width="3"/>
          <path d="M48,46 L70,48 L67,62 L47,60 Z" fill="{jacket}" stroke="{O}" stroke-width="2"/>
          <rect x="45" y="72" width="23" height="6" fill="{visor}" stroke="{O}" stroke-width="1.5"/>
          <path d="M62,74 L50,88 L34,104" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
          <path d="M28,102 L42,104 L40,112 L24,110 Z" fill="{shoe}" stroke="{O}" stroke-width="2.5"/>
          <path d="M64,52 L78,58 L88,52" stroke="{jacket}" stroke-width="8" stroke-linecap="round"/>
          <circle cx="89" cy="50" r="5" fill="{dark}" stroke="{O}" stroke-width="2"/>
          <circle cx="62" cy="30" r="13" fill="{skin}" stroke="{O}" stroke-width="3"/>
          <path d="M47,28 C46,12 75,11 75,26 L68,20 L54,22 Z" fill="{dark}" stroke="{O}" stroke-width="2.5"/>
          <rect x="52" y="24" width="24" height="9" rx="3" fill="{visor}" stroke="{O}" stroke-width="2.5"/>
          <line x1="56" y1="28" x2="72" y2="28" stroke="#FFFFFF" stroke-width="2"/>
        </g>"""
    elif pose == "jump":
        body = f"""
        <g id="cyber-jump">
          <g transform="translate(20, 24)">
            <rect x="0" y="0" width="24" height="34" rx="5" fill="#1E293B" stroke="{O}" stroke-width="3"/>
            <rect x="5" y="6" width="14" height="5" rx="2" fill="{visor}"/>
            <rect x="5" y="15" width="14" height="5" rx="2" fill="#A855F7"/>
          </g>
          <path d="M48,68 L38,76 L52,82" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
          <path d="M48,78 L62,80 L60,88 L46,86 Z" fill="{shoe}" stroke="{O}" stroke-width="2.5"/>
          <path d="M58,68 L72,74 L84,70" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
          <path d="M80,68 L94,72 L90,80 L76,76 Z" fill="{shoe}" stroke="{O}" stroke-width="2.5"/>
          <path d="M46,40 L68,42 L64,72 L44,70 Z" fill="{dark}" stroke="{O}" stroke-width="3"/>
          <path d="M46,40 L68,42 L65,56 L45,54 Z" fill="{jacket}" stroke="{O}" stroke-width="2"/>
          <path d="M62,44 L78,46 L92,38" stroke="{jacket}" stroke-width="8" stroke-linecap="round"/>
          <circle cx="94" cy="36" r="5" fill="{dark}" stroke="{O}" stroke-width="2"/>
          <circle cx="60" cy="24" r="13" fill="{skin}" stroke="{O}" stroke-width="3"/>
          <path d="M45,22 C44,6 73,5 73,20 L66,14 L52,16 Z" fill="{dark}" stroke="{O}" stroke-width="2.5"/>
          <rect x="50" y="18" width="24" height="9" rx="3" fill="{visor}" stroke="{O}" stroke-width="2.5"/>
          <line x1="54" y1="22" x2="70" y2="22" stroke="#FFFFFF" stroke-width="2"/>
        </g>"""
    elif pose == "slide":
        body = f"""
        <g id="cyber-slide">
          <ellipse cx="40" cy="112" rx="18" ry="4" fill="#22D3EE" opacity="0.5"/>
          <ellipse cx="75" cy="113" rx="24" ry="4" fill="#0EA5E9" opacity="0.6"/>
          <g transform="translate(24, 35) rotate(15)">
            <path d="M28,48 L54,50 L50,72 L26,70 Z" fill="{jacket}" stroke="{O}" stroke-width="2.5"/>
          </g>
          <path d="M36,92 L14,98 L4,104" stroke="{O}" stroke-width="9" stroke-linecap="round"/>
          <path d="M62,94 L92,102 L108,106" stroke="{O}" stroke-width="10" stroke-linecap="round"/>
          <path d="M106,103 L120,107 L118,113 L104,110 Z" fill="{shoe}" stroke="{O}" stroke-width="2"/>
          <g transform="translate(42, 60)">
            <circle cx="26" cy="18" r="11" fill="{skin}" stroke="{O}" stroke-width="2.5"/>
            <path d="M14,15 C14,4 37,4 37,15 Z" fill="{dark}" stroke="{O}" stroke-width="2"/>
            <rect x="18" y="13" width="20" height="7" rx="2" fill="{visor}" stroke="{O}" stroke-width="2"/>
          </g>
        </g>"""
    else: # caught
        body = f"""
        <g id="cyber-caught">
          <g transform="translate(62, 4)">
            <polygon points="10,0 12,6 18,7 13,11 15,17 10,13 5,17 7,11 2,7 8,6" fill="#22D3EE" stroke="{O}" stroke-width="1.5"/>
          </g>
          <g transform="translate(20, 20) rotate(-25)">
            <path d="M44,46 L68,48 L64,78 L42,76 Z" fill="{jacket}" stroke="{O}" stroke-width="3"/>
            <path d="M44,48 L26,30 L18,22" stroke="{O}" stroke-width="8" stroke-linecap="round"/>
            <path d="M66,50 L84,36 L94,28" stroke="{O}" stroke-width="8" stroke-linecap="round"/>
            <path d="M46,76 L34,90 L24,106" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
            <path d="M60,78 L78,88 L94,96" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
            <circle cx="58" cy="30" r="13" fill="{skin}" stroke="{O}" stroke-width="3"/>
            <rect x="48" y="24" width="24" height="9" rx="3" fill="#EF4444" stroke="{O}" stroke-width="2"/>
            <text x="60" y="31" font-family="sans-serif" font-weight="900" font-size="6" fill="#FFF" text-anchor="middle">ERR</text>
          </g>
        </g>"""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="100%" height="100%">{body}</svg>'

# ==============================================================================
# KARAKTER 4: SULTAN GABUT (Tuxedo Elegan, Kacamata Hitam, Koper Emas)
# ==============================================================================
def get_sultan_svg(pose="run1"):
    suit = "#18181B"
    shirt = "#FFFFFF"
    tie = "#E11D48"
    gold = "#FACC15"
    skin = "#FDBA74"

    if pose == "run1":
        body = f"""
        <g id="sultan-run1">
          <!-- Koper Emas Berkilau di Tangan Kiri -->
          <g transform="translate(14, 48) rotate(12)">
            <rect x="0" y="0" width="26" height="20" rx="3" fill="{gold}" stroke="{O}" stroke-width="2.5"/>
            <rect x="9" y="-5" width="8" height="5" fill="none" stroke="{O}" stroke-width="2.5"/>
            <text x="13" y="14" font-family="sans-serif" font-weight="900" font-size="10" fill="{O}" text-anchor="middle">$</text>
          </g>
          <path d="M52,48 L36,52" stroke="{suit}" stroke-width="8" stroke-linecap="round"/>
          <path d="M62,74 L78,88 L92,98" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
          <path d="M88,96 L104,100 L102,108 L86,105 Z" fill="#78350F" stroke="{O}" stroke-width="2"/>
          <!-- Jas Tuxedo -->
          <path d="M48,46 L70,48 L66,76 L46,74 Z" fill="{suit}" stroke="{O}" stroke-width="3"/>
          <polygon points="54,47 64,47 59,66" fill="{shirt}"/>
          <polygon points="58,48 60,48 61,62 59,65 57,62" fill="{tie}"/>
          <path d="M52,74 L38,88 L24,102" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
          <path d="M18,100 L32,102 L30,110 L14,108 Z" fill="#78350F" stroke="{O}" stroke-width="2"/>
          <path d="M64,52 L78,60 L86,54" stroke="{suit}" stroke-width="8" stroke-linecap="round"/>
          <circle cx="87" cy="53" r="4.5" fill="{skin}" stroke="{O}" stroke-width="2"/>
          <!-- Kepala + Rambut Klimis + Kacamata Sultan -->
          <circle cx="62" cy="30" r="13" fill="{skin}" stroke="{O}" stroke-width="3"/>
          <path d="M49,25 C49,13 73,12 75,23 Q65,18 50,25 Z" fill="{O}"/>
          <rect x="53" y="25" width="21" height="7" rx="2" fill="{O}"/>
          <line x1="56" y1="27" x2="61" y2="27" stroke="#FFF" stroke-width="1.5"/>
          <line x1="66" y1="27" x2="71" y2="27" stroke="#FFF" stroke-width="1.5"/>
          <path d="M60,36 Q66,40 70,35" stroke="{O}" stroke-width="2" fill="none"/>
        </g>"""
    elif pose in ("run2", "run4"):
        body = f"""
        <g id="sultan-run2">
          <g transform="translate(14, 44) rotate(6)">
            <rect x="0" y="0" width="26" height="20" rx="3" fill="{gold}" stroke="{O}" stroke-width="2.5"/>
            <rect x="9" y="-5" width="8" height="5" fill="none" stroke="{O}" stroke-width="2.5"/>
            <text x="13" y="14" font-family="sans-serif" font-weight="900" font-size="10" fill="{O}" text-anchor="middle">$</text>
          </g>
          <path d="M52,46 L36,48" stroke="{suit}" stroke-width="8" stroke-linecap="round"/>
          <path d="M60,72 L68,84 L76,96" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
          <path d="M72,94 L86,97 L84,105 L70,102 Z" fill="#78350F" stroke="{O}" stroke-width="2"/>
          <path d="M48,44 L70,46 L66,74 L46,72 Z" fill="{suit}" stroke="{O}" stroke-width="3"/>
          <polygon points="54,45 64,45 59,64" fill="{shirt}"/>
          <polygon points="58,46 60,46 61,60 59,63 57,60" fill="{tie}"/>
          <path d="M52,72 L48,84 L44,98" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
          <path d="M38,96 L52,98 L50,106 L36,104 Z" fill="#78350F" stroke="{O}" stroke-width="2"/>
          <path d="M64,50 L74,58 L78,66" stroke="{suit}" stroke-width="8" stroke-linecap="round"/>
          <circle cx="79" cy="68" r="4.5" fill="{skin}" stroke="{O}" stroke-width="2"/>
          <circle cx="62" cy="28" r="13" fill="{skin}" stroke="{O}" stroke-width="3"/>
          <path d="M49,23 C49,11 73,10 75,21 Q65,16 50,23 Z" fill="{O}"/>
          <rect x="53" y="23" width="21" height="7" rx="2" fill="{O}"/>
          <path d="M60,34 Q66,38 70,33" stroke="{O}" stroke-width="2" fill="none"/>
        </g>"""
    elif pose == "run3":
        body = f"""
        <g id="sultan-run3">
          <g transform="translate(14, 48) rotate(16)">
            <rect x="0" y="0" width="26" height="20" rx="3" fill="{gold}" stroke="{O}" stroke-width="2.5"/>
            <rect x="9" y="-5" width="8" height="5" fill="none" stroke="{O}" stroke-width="2.5"/>
            <text x="13" y="14" font-family="sans-serif" font-weight="900" font-size="10" fill="{O}" text-anchor="middle">$</text>
          </g>
          <path d="M52,48 L36,52" stroke="{suit}" stroke-width="8" stroke-linecap="round"/>
          <path d="M52,74 L68,86 L86,96" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
          <path d="M82,94 L98,97 L96,105 L80,102 Z" fill="#78350F" stroke="{O}" stroke-width="2"/>
          <path d="M48,46 L70,48 L66,76 L46,74 Z" fill="{suit}" stroke="{O}" stroke-width="3"/>
          <polygon points="54,47 64,47 59,66" fill="{shirt}"/>
          <polygon points="58,48 60,48 61,62 59,65 57,62" fill="{tie}"/>
          <path d="M62,74 L50,88 L34,104" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
          <path d="M28,102 L42,104 L40,112 L24,110 Z" fill="#78350F" stroke="{O}" stroke-width="2"/>
          <path d="M64,52 L78,58 L88,52" stroke="{suit}" stroke-width="8" stroke-linecap="round"/>
          <circle cx="89" cy="50" r="4.5" fill="{skin}" stroke="{O}" stroke-width="2"/>
          <circle cx="62" cy="30" r="13" fill="{skin}" stroke="{O}" stroke-width="3"/>
          <path d="M49,25 C49,13 73,12 75,23 Q65,18 50,25 Z" fill="{O}"/>
          <rect x="53" y="25" width="21" height="7" rx="2" fill="{O}"/>
          <path d="M60,36 Q66,40 70,35" stroke="{O}" stroke-width="2" fill="none"/>
        </g>"""
    elif pose == "jump":
        body = f"""
        <g id="sultan-jump">
          <g transform="translate(12, 32) rotate(-10)">
            <rect x="0" y="0" width="26" height="20" rx="3" fill="{gold}" stroke="{O}" stroke-width="2.5"/>
            <rect x="9" y="-5" width="8" height="5" fill="none" stroke="{O}" stroke-width="2.5"/>
            <text x="13" y="14" font-family="sans-serif" font-weight="900" font-size="10" fill="{O}" text-anchor="middle">$</text>
          </g>
          <path d="M48,42 L36,38" stroke="{suit}" stroke-width="8" stroke-linecap="round"/>
          <path d="M48,68 L38,76 L52,82" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
          <path d="M48,78 L62,80 L60,88 L46,86 Z" fill="#78350F" stroke="{O}" stroke-width="2"/>
          <path d="M58,68 L72,74 L84,70" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
          <path d="M80,68 L94,72 L90,80 L76,76 Z" fill="#78350F" stroke="{O}" stroke-width="2"/>
          <path d="M46,40 L68,42 L64,72 L44,70 Z" fill="{suit}" stroke="{O}" stroke-width="3"/>
          <polygon points="52,41 62,41 57,60" fill="{shirt}"/>
          <polygon points="56,42 58,42 59,56 57,59 55,56" fill="{tie}"/>
          <path d="M62,44 L78,46 L92,38" stroke="{suit}" stroke-width="8" stroke-linecap="round"/>
          <circle cx="94" cy="36" r="4.5" fill="{skin}" stroke="{O}" stroke-width="2"/>
          <circle cx="60" cy="24" r="13" fill="{skin}" stroke="{O}" stroke-width="3"/>
          <path d="M47,19 C47,7 71,6 73,17 Q63,12 48,19 Z" fill="{O}"/>
          <rect x="51" y="19" width="21" height="7" rx="2" fill="{O}"/>
        </g>"""
    elif pose == "slide":
        body = f"""
        <g id="sultan-slide">
          <ellipse cx="40" cy="112" rx="18" ry="4" fill="#FACC15" opacity="0.5"/>
          <g transform="translate(14, 76)">
            <rect x="0" y="0" width="24" height="18" rx="3" fill="{gold}" stroke="{O}" stroke-width="2"/>
          </g>
          <g transform="translate(24, 35) rotate(15)">
            <path d="M28,48 L54,50 L50,72 L26,70 Z" fill="{suit}" stroke="{O}" stroke-width="2.5"/>
          </g>
          <path d="M36,92 L14,98 L4,104" stroke="{O}" stroke-width="9" stroke-linecap="round"/>
          <path d="M62,94 L92,102 L108,106" stroke="{O}" stroke-width="10" stroke-linecap="round"/>
          <path d="M106,103 L120,107 L118,113 L104,110 Z" fill="#78350F" stroke="{O}" stroke-width="2"/>
          <g transform="translate(42, 60)">
            <circle cx="26" cy="18" r="11" fill="{skin}" stroke="{O}" stroke-width="2.5"/>
            <path d="M15,13 C15,4 35,4 37,12 Z" fill="{O}"/>
            <rect x="18" y="14" width="18" height="6" rx="1.5" fill="{O}"/>
          </g>
        </g>"""
    else: # caught
        body = f"""
        <g id="sultan-caught">
          <g transform="translate(6, 12) rotate(-25)">
            <rect x="0" y="0" width="26" height="20" rx="3" fill="{gold}" stroke="{O}" stroke-width="2.5"/>
            <circle cx="14" cy="-6" r="4" fill="{gold}" stroke="{O}" stroke-width="1.5"/>
            <circle cx="28" cy="-2" r="4" fill="{gold}" stroke="{O}" stroke-width="1.5"/>
          </g>
          <g transform="translate(20, 20) rotate(-25)">
            <path d="M44,46 L68,48 L64,78 L42,76 Z" fill="{suit}" stroke="{O}" stroke-width="3"/>
            <path d="M44,48 L26,30 L18,22" stroke="{O}" stroke-width="8" stroke-linecap="round"/>
            <path d="M66,50 L84,36 L94,28" stroke="{O}" stroke-width="8" stroke-linecap="round"/>
            <path d="M46,76 L34,90 L24,106" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
            <path d="M60,78 L78,88 L94,96" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
            <circle cx="58" cy="30" r="13" fill="{skin}" stroke="{O}" stroke-width="3"/>
            <path d="M51,27 L57,33 M57,27 L51,33" stroke="{O}" stroke-width="2.5"/>
            <path d="M62,27 L68,33 M68,27 L62,33" stroke="{O}" stroke-width="2.5"/>
          </g>
        </g>"""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="100%" height="100%">{body}</svg>'


if __name__ == "__main__":
    base = r"d:\SEMARANG\SEMESTER 1\Pemrograman I\PROJECT GAME\game\images\chars"
    poses = ["run1", "run2", "run3", "run4", "jump", "slide", "caught"]

    for p in poses:
        p_lookup = "run2" if p == "run4" else p
        create_svg(os.path.join(base, "ninja", f"{p}.svg"), get_ninja_svg(p_lookup))
        create_svg(os.path.join(base, "cyber", f"{p}.svg"), get_cyber_svg(p_lookup))
        create_svg(os.path.join(base, "sultan", f"{p}.svg"), get_sultan_svg(p_lookup))

    print("ALL NEW CHARACTER SETS GENERATED!")
