import os

def create_svg(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content.strip())
    print(f"Generated: {path}")

# ==============================================================================
# 1. KARAKTER MALING (THIEF)
# ==============================================================================

# Common thief elements:
# - Black beanie with grey folded rim
# - Domino eye mask with white cartoon eyes and dark pupils
# - Striped shirt (black and charcoal grey)
# - Leather burglar belt with brass buckle
# - Dark pants, red & white sneakers
# - Burlap loot bag (karung jarahan) with Rp symbol
# - Sneaky burglar smile

def get_thief_svg(pose="run1"):
    # Common defs (gradients and filters)
    defs = """
    <defs>
      <linearGradient id="sackGrad" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#C89666"/>
        <stop offset="70%" stop-color="#9C6B3E"/>
        <stop offset="100%" stop-color="#734C26"/>
      </linearGradient>
      <linearGradient id="shirtStripe" x1="0%" y1="0%" x2="100%" y2="0%">
        <stop offset="0%" stop-color="#222"/>
        <stop offset="50%" stop-color="#3A3D40"/>
        <stop offset="100%" stop-color="#1A1A1A"/>
      </linearGradient>
      <radialGradient id="sweatGlow" cx="50%" cy="50%" r="50%">
        <stop offset="0%" stop-color="#70D6FF" stop-opacity="0.9"/>
        <stop offset="100%" stop-color="#00A6FB" stop-opacity="0.4"/>
      </radialGradient>
      <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">
        <feDropShadow dx="2" dy="3" stdDeviation="2" flood-color="#000" flood-opacity="0.4"/>
      </filter>
    </defs>
    """

    if pose == "run1":
        # Run Pose 1: Left leg stretched forward, right leg back, sack high
        body = """
        <g id="thief-run1" filter="url(#shadow)">
          <!-- Loot Sack on Back -->
          <g transform="translate(12, 18) rotate(-12)">
            <ellipse cx="26" cy="30" rx="24" ry="26" fill="url(#sackGrad)" stroke="#5A3A1A" stroke-width="2.5"/>
            <!-- Sack ties & folds -->
            <path d="M42,12 Q48,6 52,14 Q46,18 42,12 Z" fill="#9C6B3E" stroke="#5A3A1A" stroke-width="2"/>
            <path d="M44,12 L54,18" stroke="#5A3A1A" stroke-width="2"/>
            <path d="M12,28 Q26,38 40,28" stroke="#734C26" stroke-width="2" fill="none" opacity="0.6"/>
            <path d="M16,38 Q28,48 36,40" stroke="#734C26" stroke-width="2" fill="none" opacity="0.6"/>
            <!-- Rp Symbol -->
            <text x="24" y="38" font-family="'Bungee', Impact, sans-serif" font-weight="bold" font-size="14" fill="#FFD166" stroke="#9C6B3E" stroke-width="0.8" text-anchor="middle">Rp</text>
            <!-- Patch on sack -->
            <rect x="10" y="16" width="10" height="9" rx="1" fill="#734C26" stroke="#4A2E12" stroke-width="1.5"/>
            <path d="M8,18 L22,22 M8,22 L22,18" stroke="#FFF" stroke-width="0.8" opacity="0.5"/>
          </g>

          <!-- Back Arm holding sack strap -->
          <path d="M52,48 Q44,42 38,36" stroke="#1F2022" stroke-width="8" stroke-linecap="round"/>
          <circle cx="36" cy="34" r="5" fill="#333"/> <!-- Glove -->

          <!-- Back Leg (Right leg - pushing behind) -->
          <g>
            <path d="M62,75 Q72,82 82,92" stroke="#1F2022" stroke-width="9" stroke-linecap="round"/>
            <path d="M82,92 L94,102" stroke="#1F2022" stroke-width="8" stroke-linecap="round"/>
            <!-- Shoe -->
            <path d="M90,99 L104,103 Q106,108 98,110 L86,106 Z" fill="#E63946" stroke="#900C3F" stroke-width="1.5"/>
            <path d="M86,106 L102,110" stroke="#FFF" stroke-width="2.5"/> <!-- Sole -->
          </g>

          <!-- Torso (Striped burglar shirt) -->
          <g>
            <path d="M48,46 L72,48 L68,78 L46,76 Z" fill="url(#shirtStripe)"/>
            <!-- Horizontal Stripes -->
            <path d="M47,52 L71,54" stroke="#FFF" stroke-width="3" opacity="0.85"/>
            <path d="M47,60 L70,62" stroke="#FFF" stroke-width="3" opacity="0.85"/>
            <path d="M46,68 L69,70" stroke="#FFF" stroke-width="3" opacity="0.85"/>
            <!-- Belt -->
            <rect x="45" y="74" width="24" height="6" fill="#111" rx="1"/>
            <rect x="54" y="73" width="7" height="8" fill="none" stroke="#FFD166" stroke-width="1.8" rx="1"/>
          </g>

          <!-- Front Leg (Left leg - reaching forward) -->
          <g>
            <path d="M52,76 Q42,86 32,96" stroke="#2B2D42" stroke-width="10" stroke-linecap="round"/>
            <path d="M32,96 L22,108" stroke="#2B2D42" stroke-width="9" stroke-linecap="round"/>
            <!-- Shoe -->
            <path d="M16,106 L30,108 L28,116 L12,114 Q10,108 16,106 Z" fill="#E63946" stroke="#900C3F" stroke-width="1.5"/>
            <path d="M11,114 L28,116" stroke="#FFF" stroke-width="3"/> <!-- Sole -->
          </g>

          <!-- Front Arm (Pumping) -->
          <g>
            <path d="M64,52 Q76,60 84,54" stroke="#2B2D42" stroke-width="8" stroke-linecap="round"/>
            <circle cx="86" cy="52" r="5.5" fill="#111"/> <!-- Black glove clenched -->
          </g>

          <!-- Head & Mask -->
          <g>
            <!-- Neck -->
            <rect x="54" y="38" width="8" height="9" fill="#F4A261"/>
            <!-- Face -->
            <ellipse cx="62" cy="30" rx="13" ry="12" fill="#F4A261"/>
            <!-- Smirk mouth -->
            <path d="M60,36 Q66,39 71,34" stroke="#8D3B1B" stroke-width="2" fill="none" stroke-linecap="round"/>
            <path d="M63,36 Q66,37 69,35" stroke="#FFF" stroke-width="1.5" fill="none"/> <!-- Teeth grin -->
            <!-- Beanie Hat -->
            <path d="M50,26 C48,12 74,10 75,25 Z" fill="#111"/>
            <rect x="48" y="22" width="28" height="6" rx="2" fill="#3A3D40"/> <!-- Beanie fold rim -->
            <circle cx="62" cy="11" r="3.5" fill="#3A3D40"/> <!-- Pom-pom -->
            <!-- Domino Mask -->
            <path d="M51,27 Q63,25 74,27 Q75,32 70,33 Q63,31 55,33 Q50,32 51,27 Z" fill="#111"/>
            <!-- Eyes (Focused/Shifty) -->
            <ellipse cx="58" cy="29" rx="3.5" ry="3" fill="#FFF"/>
            <ellipse cx="68" cy="29" rx="3.5" ry="3" fill="#FFF"/>
            <circle cx="60" cy="29" r="1.8" fill="#111"/>
            <circle cx="70" cy="29" r="1.8" fill="#111"/>
            <circle cx="61" cy="28" r="0.6" fill="#FFF"/>
            <circle cx="71" cy="28" r="0.6" fill="#FFF"/>
            <!-- Sweat drop (running hard!) -->
            <path d="M46,24 Q43,28 46,31 Q49,28 46,24 Z" fill="url(#sweatGlow)"/>
          </g>
        </g>
        """
    elif pose == "run2":
        # Run Pose 2: Passing pose, legs crossing, sack bounces
        body = """
        <g id="thief-run2" filter="url(#shadow)">
          <!-- Loot Sack on Back - higher bounce -->
          <g transform="translate(10, 12) rotate(-8)">
            <ellipse cx="26" cy="30" rx="25" ry="25" fill="url(#sackGrad)" stroke="#5A3A1A" stroke-width="2.5"/>
            <path d="M42,12 Q48,6 52,14 Q46,18 42,12 Z" fill="#9C6B3E" stroke="#5A3A1A" stroke-width="2"/>
            <path d="M44,12 L54,18" stroke="#5A3A1A" stroke-width="2"/>
            <text x="24" y="38" font-family="'Bungee', Impact, sans-serif" font-weight="bold" font-size="14" fill="#FFD166" stroke="#9C6B3E" stroke-width="0.8" text-anchor="middle">Rp</text>
            <rect x="12" y="18" width="9" height="8" rx="1" fill="#734C26" stroke="#4A2E12" stroke-width="1.5"/>
          </g>

          <!-- Back Arm holding sack -->
          <path d="M52,46 Q44,40 36,36" stroke="#1F2022" stroke-width="8" stroke-linecap="round"/>
          <circle cx="35" cy="34" r="5" fill="#333"/>

          <!-- Legs in passing phase -->
          <g>
            <!-- Left leg bent under -->
            <path d="M54,74 Q52,86 48,98" stroke="#1F2022" stroke-width="9" stroke-linecap="round"/>
            <path d="M48,98 L44,106" stroke="#1F2022" stroke-width="8" stroke-linecap="round"/>
            <path d="M38,104 L52,106 L50,112 L36,110 Z" fill="#E63946" stroke="#900C3F" stroke-width="1.5"/>
            <path d="M36,110 L50,112" stroke="#FFF" stroke-width="2.5"/>
          </g>
          <g>
            <!-- Right leg lifting forward -->
            <path d="M60,74 Q68,84 66,96" stroke="#2B2D42" stroke-width="10" stroke-linecap="round"/>
            <path d="M66,96 L76,102" stroke="#2B2D42" stroke-width="9" stroke-linecap="round"/>
            <path d="M72,100 L86,104 L84,110 L70,107 Z" fill="#E63946" stroke="#900C3F" stroke-width="1.5"/>
            <path d="M70,107 L84,110" stroke="#FFF" stroke-width="2.5"/>
          </g>

          <!-- Torso -->
          <g>
            <path d="M48,44 L72,46 L68,76 L46,74 Z" fill="url(#shirtStripe)"/>
            <path d="M47,50 L71,52" stroke="#FFF" stroke-width="3" opacity="0.85"/>
            <path d="M47,58 L70,60" stroke="#FFF" stroke-width="3" opacity="0.85"/>
            <path d="M46,66 L69,68" stroke="#FFF" stroke-width="3" opacity="0.85"/>
            <rect x="45" y="72" width="24" height="6" fill="#111" rx="1"/>
            <rect x="54" y="71" width="7" height="8" fill="none" stroke="#FFD166" stroke-width="1.8" rx="1"/>
          </g>

          <!-- Front Arm -->
          <g>
            <path d="M64,50 Q74,56 78,64" stroke="#2B2D42" stroke-width="8" stroke-linecap="round"/>
            <circle cx="79" cy="66" r="5.5" fill="#111"/>
          </g>

          <!-- Head -->
          <g>
            <rect x="54" y="36" width="8" height="9" fill="#F4A261"/>
            <ellipse cx="62" cy="28" rx="13" ry="12" fill="#F4A261"/>
            <path d="M60,34 Q66,37 71,32" stroke="#8D3B1B" stroke-width="2" fill="none" stroke-linecap="round"/>
            <path d="M63,34 Q66,35 69,33" stroke="#FFF" stroke-width="1.5" fill="none"/>
            <path d="M50,24 C48,10 74,8 75,23 Z" fill="#111"/>
            <rect x="48" y="20" width="28" height="6" rx="2" fill="#3A3D40"/>
            <circle cx="62" cy="9" r="3.5" fill="#3A3D40"/>
            <path d="M51,25 Q63,23 74,25 Q75,30 70,31 Q63,29 55,31 Q50,30 51,25 Z" fill="#111"/>
            <ellipse cx="58" cy="27" rx="3.5" ry="3" fill="#FFF"/>
            <ellipse cx="68" cy="27" rx="3.5" ry="3" fill="#FFF"/>
            <circle cx="60" cy="27" r="1.8" fill="#111"/>
            <circle cx="70" cy="27" r="1.8" fill="#111"/>
            <circle cx="61" cy="26" r="0.6" fill="#FFF"/>
            <circle cx="71" cy="26" r="0.6" fill="#FFF"/>
          </g>
        </g>
        """
    elif pose == "run3":
        # Run Pose 3: Right leg stretched forward, left leg back
        body = """
        <g id="thief-run3" filter="url(#shadow)">
          <!-- Loot Sack -->
          <g transform="translate(14, 16) rotate(-16)">
            <ellipse cx="26" cy="30" rx="24" ry="26" fill="url(#sackGrad)" stroke="#5A3A1A" stroke-width="2.5"/>
            <path d="M42,12 Q48,6 52,14 Q46,18 42,12 Z" fill="#9C6B3E" stroke="#5A3A1A" stroke-width="2"/>
            <path d="M44,12 L54,18" stroke="#5A3A1A" stroke-width="2"/>
            <text x="24" y="38" font-family="'Bungee', Impact, sans-serif" font-weight="bold" font-size="14" fill="#FFD166" stroke="#9C6B3E" stroke-width="0.8" text-anchor="middle">Rp</text>
            <rect x="10" y="16" width="10" height="9" rx="1" fill="#734C26" stroke="#4A2E12" stroke-width="1.5"/>
          </g>

          <!-- Back Arm -->
          <path d="M52,48 Q44,42 38,36" stroke="#1F2022" stroke-width="8" stroke-linecap="round"/>
          <circle cx="36" cy="34" r="5" fill="#333"/>

          <!-- Back Leg (Left leg pushing back) -->
          <g>
            <path d="M52,76 Q64,84 78,92" stroke="#1F2022" stroke-width="9" stroke-linecap="round"/>
            <path d="M78,92 L92,99" stroke="#1F2022" stroke-width="8" stroke-linecap="round"/>
            <path d="M88,96 L102,99 Q104,105 96,107 L84,103 Z" fill="#E63946" stroke="#900C3F" stroke-width="1.5"/>
            <path d="M84,103 L100,107" stroke="#FFF" stroke-width="2.5"/>
          </g>

          <!-- Torso -->
          <g>
            <path d="M48,46 L72,48 L68,78 L46,76 Z" fill="url(#shirtStripe)"/>
            <path d="M47,52 L71,54" stroke="#FFF" stroke-width="3" opacity="0.85"/>
            <path d="M47,60 L70,62" stroke="#FFF" stroke-width="3" opacity="0.85"/>
            <path d="M46,68 L69,70" stroke="#FFF" stroke-width="3" opacity="0.85"/>
            <rect x="45" y="74" width="24" height="6" fill="#111" rx="1"/>
            <rect x="54" y="73" width="7" height="8" fill="none" stroke="#FFD166" stroke-width="1.8" rx="1"/>
          </g>

          <!-- Front Leg (Right leg lunging forward) -->
          <g>
            <path d="M62,76 Q54,88 44,98" stroke="#2B2D42" stroke-width="10" stroke-linecap="round"/>
            <path d="M44,98 L34,110" stroke="#2B2D42" stroke-width="9" stroke-linecap="round"/>
            <path d="M28,108 L42,110 L40,118 L24,116 Q22,110 28,108 Z" fill="#E63946" stroke="#900C3F" stroke-width="1.5"/>
            <path d="M23,116 L40,118" stroke="#FFF" stroke-width="3"/>
          </g>

          <!-- Front Arm (Reaching forward) -->
          <g>
            <path d="M64,52 Q78,58 88,52" stroke="#2B2D42" stroke-width="8" stroke-linecap="round"/>
            <circle cx="90" cy="50" r="5.5" fill="#111"/>
          </g>

          <!-- Head -->
          <g>
            <rect x="54" y="38" width="8" height="9" fill="#F4A261"/>
            <ellipse cx="62" cy="30" rx="13" ry="12" fill="#F4A261"/>
            <path d="M60,36 Q66,39 71,34" stroke="#8D3B1B" stroke-width="2" fill="none" stroke-linecap="round"/>
            <path d="M63,36 Q66,37 69,35" stroke="#FFF" stroke-width="1.5" fill="none"/>
            <path d="M50,26 C48,12 74,10 75,25 Z" fill="#111"/>
            <rect x="48" y="22" width="28" height="6" rx="2" fill="#3A3D40"/>
            <circle cx="62" cy="11" r="3.5" fill="#3A3D40"/>
            <path d="M51,27 Q63,25 74,27 Q75,32 70,33 Q63,31 55,33 Q50,32 51,27 Z" fill="#111"/>
            <ellipse cx="58" cy="29" rx="3.5" ry="3" fill="#FFF"/>
            <ellipse cx="68" cy="29" rx="3.5" ry="3" fill="#FFF"/>
            <circle cx="60" cy="29" r="1.8" fill="#111"/>
            <circle cx="70" cy="29" r="1.8" fill="#111"/>
            <circle cx="61" cy="28" r="0.6" fill="#FFF"/>
            <circle cx="71" cy="28" r="0.6" fill="#FFF"/>
          </g>
        </g>
        """
    elif pose == "jump":
        # Jump Pose: Body tucked high, legs bent up, sack floating with momentum
        body = """
        <g id="thief-jump" filter="url(#shadow)">
          <!-- Loot Sack lifted high -->
          <g transform="translate(10, 6) rotate(-22)">
            <ellipse cx="26" cy="30" rx="26" ry="28" fill="url(#sackGrad)" stroke="#5A3A1A" stroke-width="2.5"/>
            <path d="M42,12 Q48,6 52,14 Q46,18 42,12 Z" fill="#9C6B3E" stroke="#5A3A1A" stroke-width="2"/>
            <path d="M44,12 L54,18" stroke="#5A3A1A" stroke-width="2"/>
            <text x="24" y="38" font-family="'Bungee', Impact, sans-serif" font-weight="bold" font-size="14" fill="#FFD166" stroke="#9C6B3E" stroke-width="0.8" text-anchor="middle">Rp</text>
          </g>

          <!-- Back Arm clutching sack firmly -->
          <path d="M50,42 Q40,36 32,30" stroke="#1F2022" stroke-width="8" stroke-linecap="round"/>
          <circle cx="30" cy="28" r="5" fill="#333"/>

          <!-- Both Legs Tucked Up for clearance! -->
          <g>
            <!-- Left leg tucked back-up -->
            <path d="M48,68 Q36,74 40,86" stroke="#1F2022" stroke-width="9" stroke-linecap="round"/>
            <path d="M40,86 L56,90" stroke="#1F2022" stroke-width="8" stroke-linecap="round"/>
            <path d="M52,86 L66,88 L64,96 L50,94 Z" fill="#E63946" stroke="#900C3F" stroke-width="1.5"/>
            <path d="M50,94 L64,96" stroke="#FFF" stroke-width="2.5"/>
          </g>
          <g>
            <!-- Right leg tucked forward-up -->
            <path d="M58,68 Q68,76 76,72" stroke="#2B2D42" stroke-width="10" stroke-linecap="round"/>
            <path d="M76,72 L86,84" stroke="#2B2D42" stroke-width="9" stroke-linecap="round"/>
            <path d="M82,82 L96,86 L92,94 L78,90 Z" fill="#E63946" stroke="#900C3F" stroke-width="1.5"/>
            <path d="M78,90 L92,94" stroke="#FFF" stroke-width="2.5"/>
          </g>

          <!-- Torso angled up -->
          <g>
            <path d="M46,40 L70,42 L66,72 L44,70 Z" fill="url(#shirtStripe)"/>
            <path d="M45,46 L69,48" stroke="#FFF" stroke-width="3" opacity="0.85"/>
            <path d="M45,54 L68,56" stroke="#FFF" stroke-width="3" opacity="0.85"/>
            <path d="M44,62 L67,64" stroke="#FFF" stroke-width="3" opacity="0.85"/>
            <rect x="43" y="68" width="24" height="6" fill="#111" rx="1"/>
            <rect x="52" y="67" width="7" height="8" fill="none" stroke="#FFD166" stroke-width="1.8" rx="1"/>
          </g>

          <!-- Front Arm reaching forward/up -->
          <g>
            <path d="M62,44 Q76,46 90,38" stroke="#2B2D42" stroke-width="8" stroke-linecap="round"/>
            <circle cx="92" cy="36" r="5.5" fill="#111"/>
          </g>

          <!-- Head looking determined -->
          <g>
            <rect x="52" y="32" width="8" height="9" fill="#F4A261"/>
            <ellipse cx="60" cy="24" rx="13" ry="12" fill="#F4A261"/>
            <!-- Open mouth grimace/exertion -->
            <path d="M58,30 Q64,34 68,30 Q63,33 58,30 Z" fill="#8D3B1B" stroke="#8D3B1B" stroke-width="1"/>
            <path d="M48,20 C46,6 72,4 73,19 Z" fill="#111"/>
            <rect x="46" y="16" width="28" height="6" rx="2" fill="#3A3D40"/>
            <circle cx="60" cy="5" r="3.5" fill="#3A3D40"/>
            <path d="M49,21 Q61,19 72,21 Q73,26 68,27 Q61,25 53,27 Q48,26 49,21 Z" fill="#111"/>
            <ellipse cx="56" cy="23" rx="3.5" ry="3" fill="#FFF"/>
            <ellipse cx="66" cy="23" rx="3.5" ry="3" fill="#FFF"/>
            <circle cx="58" cy="23" r="1.8" fill="#111"/>
            <circle cx="68" cy="23" r="1.8" fill="#111"/>
            <circle cx="59" cy="22" r="0.6" fill="#FFF"/>
            <circle cx="69" cy="22" r="0.6" fill="#FFF"/>
            <!-- Sweat drop -->
            <path d="M43,18 Q40,22 43,25 Q46,22 43,18 Z" fill="url(#sweatGlow)"/>
          </g>
        </g>
        """
    elif pose == "slide":
        # Slide Pose: Low horizontal profile (sliding under obstacles like clotheslines)
        body = """
        <g id="thief-slide" filter="url(#shadow)">
          <!-- Friction smoke / dust under body -->
          <ellipse cx="40" cy="112" rx="16" ry="4" fill="#E2E8F0" opacity="0.6"/>
          <ellipse cx="70" cy="113" rx="20" ry="4" fill="#CBD5E1" opacity="0.7"/>

          <!-- Loot sack dragged low on back -->
          <g transform="translate(15, 68) rotate(-5)">
            <ellipse cx="22" cy="18" rx="20" ry="16" fill="url(#sackGrad)" stroke="#5A3A1A" stroke-width="2"/>
            <text x="22" y="23" font-family="'Bungee', Impact, sans-serif" font-weight="bold" font-size="11" fill="#FFD166" text-anchor="middle">Rp</text>
          </g>

          <!-- Torso almost horizontal -->
          <g transform="translate(20, 30) rotate(15)">
            <path d="M30,50 L56,52 L52,74 L28,72 Z" fill="url(#shirtStripe)"/>
            <path d="M29,56 L55,58" stroke="#FFF" stroke-width="2.5" opacity="0.85"/>
            <path d="M29,64 L54,66" stroke="#FFF" stroke-width="2.5" opacity="0.85"/>
          </g>

          <!-- Back Leg extended backward on ground -->
          <path d="M35,92 L14,98 L6,104" stroke="#1F2022" stroke-width="8" stroke-linecap="round"/>
          <path d="M4,102 L14,105 L12,111 L2,108 Z" fill="#E63946" stroke="#900C3F" stroke-width="1.2"/>

          <!-- Front Leg sliding straight forward -->
          <path d="M62,94 L90,102 L106,106" stroke="#2B2D42" stroke-width="9" stroke-linecap="round"/>
          <path d="M104,103 L118,107 L116,113 L102,110 Z" fill="#E63946" stroke="#900C3F" stroke-width="1.2"/>
          <path d="M102,110 L116,113" stroke="#FFF" stroke-width="2"/>

          <!-- Sliding arm stabilizing on ground -->
          <path d="M58,82 L70,98 L78,104" stroke="#2B2D42" stroke-width="7" stroke-linecap="round"/>
          <circle cx="80" cy="106" r="4.5" fill="#111"/>

          <!-- Head ducked low -->
          <g transform="translate(42, 60)">
            <ellipse cx="26" cy="18" rx="11" ry="10" fill="#F4A261"/>
            <path d="M16,15 C14,4 36,2 37,14 Z" fill="#111"/>
            <rect x="14" y="12" width="24" height="5" rx="1.5" fill="#3A3D40"/>
            <path d="M16,16 Q26,14 36,16 Q37,20 33,21 Q26,19 19,21 Z" fill="#111"/>
            <ellipse cx="23" cy="18" rx="3" ry="2.5" fill="#FFF"/>
            <ellipse cx="32" cy="18" rx="3" ry="2.5" fill="#FFF"/>
            <circle cx="25" cy="18" r="1.5" fill="#111"/>
            <circle cx="34" cy="18" r="1.5" fill="#111"/>
            <!-- Teeth gritting -->
            <path d="M24,24 L32,23" stroke="#FFF" stroke-width="2" stroke-linecap="round"/>
            <path d="M24,24 L32,23" stroke="#8D3B1B" stroke-width="0.8"/>
          </g>
        </g>
        """
    elif pose == "caught":
        # Caught Pose: Tripped / Busted / Falling backward, stars swirling!
        body = """
        <g id="thief-caught" filter="url(#shadow)">
          <!-- Loot sack flying open! -->
          <g transform="translate(6, 10) rotate(-45)">
            <ellipse cx="26" cy="30" rx="22" ry="24" fill="url(#sackGrad)" stroke="#5A3A1A" stroke-width="2"/>
            <path d="M40,10 L50,16" stroke="#5A3A1A" stroke-width="2"/>
            <!-- Flying coins popping out -->
            <circle cx="16" cy="6" r="5" fill="#FFD166" stroke="#E09F3E" stroke-width="1.5"/>
            <circle cx="34" cy="-2" r="4.5" fill="#FFD166" stroke="#E09F3E" stroke-width="1.5"/>
            <circle cx="48" cy="8" r="4" fill="#FFD166" stroke="#E09F3E" stroke-width="1.5"/>
          </g>

          <!-- Dizzy stars over head -->
          <g transform="translate(65, 8)">
            <polygon points="10,0 12,6 18,7 13,11 15,17 10,13 5,17 7,11 2,7 8,6" fill="#FFE600" stroke="#FF9900" stroke-width="0.8"/>
            <polygon points="32,6 34,11 39,12 35,15 36,20 32,17 28,20 29,15 25,12 30,11" fill="#FFE600" stroke="#FF9900" stroke-width="0.8"/>
          </g>

          <!-- Body falling backward -->
          <g transform="translate(20, 20) rotate(-25)">
            <!-- Torso -->
            <path d="M44,46 L68,48 L64,78 L42,76 Z" fill="url(#shirtStripe)"/>
            <path d="M43,52 L67,54" stroke="#FFF" stroke-width="3" opacity="0.85"/>
            <path d="M43,60 L66,62" stroke="#FFF" stroke-width="3" opacity="0.85"/>
            <!-- Arms flailing in air -->
            <path d="M44,48 Q30,34 22,24" stroke="#2B2D42" stroke-width="8" stroke-linecap="round"/>
            <circle cx="20" cy="22" r="5" fill="#111"/>
            <path d="M66,50 Q80,36 92,30" stroke="#2B2D42" stroke-width="8" stroke-linecap="round"/>
            <circle cx="94" cy="28" r="5" fill="#111"/>

            <!-- Legs kicking up in disaster -->
            <path d="M46,76 Q34,88 28,102" stroke="#1F2022" stroke-width="9" stroke-linecap="round"/>
            <path d="M28,102 L20,112" stroke="#1F2022" stroke-width="8" stroke-linecap="round"/>
            <path d="M14,110 L28,112 L26,118 L10,116 Z" fill="#E63946" stroke="#900C3F" stroke-width="1.5"/>

            <path d="M60,78 Q74,86 86,96" stroke="#2B2D42" stroke-width="10" stroke-linecap="round"/>
            <path d="M86,96 L98,90" stroke="#2B2D42" stroke-width="9" stroke-linecap="round"/>
            <path d="M96,88 L108,92 L106,98 L94,95 Z" fill="#E63946" stroke="#900C3F" stroke-width="1.5"/>

            <!-- Head with panicked expression -->
            <rect x="50" y="38" width="8" height="9" fill="#F4A261"/>
            <ellipse cx="58" cy="30" rx="13" ry="12" fill="#F4A261"/>
            <!-- Wide open shouting mouth -->
            <ellipse cx="60" cy="36" rx="5" ry="4" fill="#780000" stroke="#4A0000" stroke-width="1"/>
            <ellipse cx="60" cy="38" rx="3" ry="1.5" fill="#E63946"/> <!-- Tongue -->
            <!-- Beanie flying off slightly -->
            <g transform="translate(-2, -6) rotate(10)">
              <path d="M46,26 C44,12 70,10 71,25 Z" fill="#111"/>
              <rect x="44" y="22" width="28" height="6" rx="2" fill="#3A3D40"/>
            </g>
            <!-- X eyes or swirl dizzy eyes -->
            <path d="M51,28 L57,34 M57,28 L51,34" stroke="#FFF" stroke-width="2.5" stroke-linecap="round"/>
            <path d="M62,28 L68,34 M68,28 L62,34" stroke="#FFF" stroke-width="2.5" stroke-linecap="round"/>
          </g>
        </g>
        """

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="100%" height="100%">
      {defs}
      {body}
    </svg>"""
    return svg


# ==============================================================================
# 2. BACKGROUND KOMPLEK PERUMAHAN (SEAMLESS 1920x1080)
# ==============================================================================

def get_komplek_bg_svg():
    # Width 1920, Height 1080
    # Left edge (x=0) and Right edge (x=1920) match seamlessly.
    # Ground: y=840 (sidewalk), y=880 (asphalt road)
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="100%" height="100%" preserveAspectRatio="none">
      <defs>
        <!-- Sky Gradient: Midnight Deep Blue to Rich Twilight Violet -->
        <linearGradient id="nightSky" x1="0%" y1="0%" x2="0%" y2="100%">
          <stop offset="0%" stop-color="#0A1128"/>
          <stop offset="45%" stop-color="#1C2541"/>
          <stop offset="75%" stop-color="#2D3A63"/>
          <stop offset="85%" stop-color="#474973"/>
        </linearGradient>

        <!-- Moon Glow -->
        <radialGradient id="moonGlow" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stop-color="#FFFDF0" stop-opacity="1"/>
          <stop offset="60%" stop-color="#FFEAA7" stop-opacity="0.8"/>
          <stop offset="85%" stop-color="#FDCB6E" stop-opacity="0.3"/>
          <stop offset="100%" stop-color="#FDCB6E" stop-opacity="0"/>
        </radialGradient>

        <!-- Street Lamp Beam -->
        <linearGradient id="lampBeam" x1="50%" y1="0%" x2="50%" y2="100%">
          <stop offset="0%" stop-color="#FFEAA7" stop-opacity="0.6"/>
          <stop offset="70%" stop-color="#FFEAA7" stop-opacity="0.2"/>
          <stop offset="100%" stop-color="#FFEAA7" stop-opacity="0.0"/>
        </linearGradient>

        <!-- Window Light -->
        <linearGradient id="windowGlow" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#FFF3B0"/>
          <stop offset="100%" stop-color="#E09F3E"/>
        </linearGradient>
      </defs>

      <!-- 1. NIGHT SKY -->
      <rect x="0" y="0" width="1920" height="880" fill="url(#nightSky)"/>

      <!-- STARS -->
      <g fill="#FFF">
        <circle cx="80" cy="120" r="1.5" opacity="0.8"/>
        <circle cx="160" cy="80" r="2.2" opacity="0.9"/>
        <circle cx="280" cy="180" r="1.2" opacity="0.6"/>
        <circle cx="420" cy="110" r="2.0" opacity="0.85"/>
        <circle cx="560" cy="70" r="1.5" opacity="0.7"/>
        <circle cx="700" cy="160" r="2.5" opacity="0.9"/>
        <circle cx="850" cy="95" r="1.2" opacity="0.5"/>
        <circle cx="1020" cy="140" r="2.0" opacity="0.8"/>
        <circle cx="1180" cy="85" r="1.8" opacity="0.75"/>
        <circle cx="1320" cy="170" r="2.2" opacity="0.9"/>
        <circle cx="1480" cy="90" r="1.5" opacity="0.6"/>
        <circle cx="1650" cy="130" r="2.0" opacity="0.85"/>
        <circle cx="1800" cy="75" r="1.7" opacity="0.7"/>
      </g>

      <!-- BIG MOON -->
      <g transform="translate(1380, 160)">
        <circle cx="0" cy="0" r="85" fill="url(#moonGlow)"/>
        <circle cx="0" cy="0" r="55" fill="#FFFDF0"/>
        <!-- Moon Craters -->
        <ellipse cx="-16" cy="-12" rx="9" ry="8" fill="#F0E6D2" opacity="0.7"/>
        <ellipse cx="14" cy="18" rx="12" ry="10" fill="#F0E6D2" opacity="0.7"/>
        <ellipse cx="22" cy="-16" rx="7" ry="6" fill="#F0E6D2" opacity="0.7"/>
        <circle cx="-10" cy="24" r="5" fill="#F0E6D2" opacity="0.6"/>
      </g>

      <!-- 2. DISTANT SILHOUETTES (Rooftops, Antennas, Water Towers) -->
      <path d="M0,640 
               L60,610 L140,610 L180,640 
               L240,580 L320,580 L360,640 
               L420,620 L500,620 L540,640 
               L600,560 L700,560 L760,640 
               L820,600 L900,600 L950,640 
               L1040,570 L1140,570 L1200,640 
               L1260,610 L1340,610 L1380,640 
               L1440,560 L1540,560 L1600,640 
               L1680,590 L1760,590 L1820,640 
               L1880,610 L1920,640 
               L1920,840 L0,840 Z" fill="#151E38"/>

      <!-- Distant Antennas -->
      <g stroke="#10172C" stroke-width="2">
        <line x1="280" y1="580" x2="280" y2="520"/>
        <line x1="265" y1="535" x2="295" y2="535"/>
        <line x1="270" y1="550" x2="290" y2="550"/>

        <line x1="1100" y1="570" x2="1100" y2="510"/>
        <line x1="1085" y1="525" x2="1115" y2="525"/>

        <!-- Water tower in distance -->
        <rect x="710" y="520" width="35" height="35" rx="4" fill="#151E38"/>
        <line x1="715" y1="555" x2="710" y2="580"/>
        <line x1="740" y1="555" x2="745" y2="580"/>
      </g>

      <!-- 3. MAIN MIDGROUND: HOUSES OF KOMPLEK PERUMAHAN -->
      
      <!-- HOUSE 1 (x: 40 - 460): Modern Minimalist Komplek House -->
      <g id="house1">
        <!-- Main wall -->
        <rect x="60" y="520" width="380" height="320" fill="#2C3A57" stroke="#1D263B" stroke-width="3"/>
        <!-- Slanted modern roof -->
        <polygon points="40,520 460,450 460,520" fill="#E65100"/>
        <polygon points="40,520 250,485 240,520" fill="#BF360C"/>
        <!-- Warm glowing 2nd floor window -->
        <rect x="110" y="550" width="100" height="70" rx="3" fill="url(#windowGlow)"/>
        <line x1="160" y1="550" x2="160" y2="620" stroke="#333" stroke-width="3"/>
        <line x1="110" y1="585" x2="210" y2="585" stroke="#333" stroke-width="3"/>
        <!-- Porch canopy & Pillar -->
        <rect x="240" y="660" width="180" height="15" fill="#3E4C6D"/>
        <rect x="400" y="675" width="15" height="165" fill="#3E4C6D"/>
        <!-- Porch light -->
        <circle cx="280" cy="670" r="7" fill="#FFEAA7"/>
        <polygon points="250,675 310,675 350,840 210,840" fill="url(#lampBeam)" opacity="0.6"/>
        <!-- Front Door -->
        <rect x="260" y="685" width="60" height="155" fill="#4A2810" stroke="#2D1505" stroke-width="2"/>
        <circle cx="270" cy="765" r="3.5" fill="#FFD166"/>
        <!-- Big living room window downstairs -->
        <rect x="90" y="680" width="130" height="110" rx="4" fill="url(#windowGlow)"/>
        <line x1="155" y1="680" x2="155" y2="790" stroke="#222" stroke-width="3"/>
        <line x1="90" y1="735" x2="220" y2="735" stroke="#222" stroke-width="3"/>
        <!-- House number plate -->
        <rect x="330" y="700" width="28" height="18" rx="2" fill="#FFF"/>
        <text x="344" y="714" font-family="sans-serif" font-weight="bold" font-size="11" fill="#111" text-anchor="middle">B12</text>
        <!-- Garden fence -->
        <g stroke="#1F2438" stroke-width="3">
          <line x1="40" y1="770" x2="250" y2="770"/>
          <line x1="50" y1="740" x2="50" y2="840"/>
          <line x1="80" y1="740" x2="80" y2="840"/>
          <line x1="110" y1="740" x2="110" y2="840"/>
          <line x1="140" y1="740" x2="140" y2="840"/>
          <line x1="170" y1="740" x2="170" y2="840"/>
          <line x1="200" y1="740" x2="200" y2="840"/>
          <line x1="230" y1="740" x2="230" y2="840"/>
        </g>
      </g>

      <!-- PEKARANGAN & POHON MANGGA (Between House 1 & 2) -->
      <g id="tree1">
        <!-- Trunk -->
        <path d="M490,840 Q485,730 470,680 Q460,650 440,630" stroke="#3E2723" stroke-width="22" stroke-linecap="round" fill="none"/>
        <path d="M475,700 Q500,660 520,640" stroke="#3E2723" stroke-width="12" stroke-linecap="round" fill="none"/>
        <!-- Foliage clusters -->
        <circle cx="430" cy="610" r="55" fill="#1B4332"/>
        <circle cx="480" cy="590" r="65" fill="#2D6A4F"/>
        <circle cx="530" cy="620" r="50" fill="#1B4332"/>
        <circle cx="470" cy="540" r="45" fill="#40916C"/>
        <!-- Hanging ripe mangoes! -->
        <ellipse cx="450" cy="635" rx="5" ry="8" fill="#FFB703" transform="rotate(-15 450 635)"/>
        <ellipse cx="510" cy="640" rx="5" ry="8" fill="#FB8500" transform="rotate(10 510 640)"/>
      </g>

      <!-- HOUSE 2 (x: 580 - 1000): Traditional Indonesian Komplek House (Genteng Limasan) -->
      <g id="house2">
        <!-- Walls -->
        <rect x="620" y="560" width="370" height="280" fill="#3A4A66" stroke="#222C3D" stroke-width="3"/>
        <!-- Classic Genteng Roof -->
        <polygon points="590,560 700,460 920,460 1020,560" fill="#C0392B"/>
        <polygon points="620,560 700,460 730,560" fill="#962D22"/>
        <!-- Porch -->
        <rect x="740" y="680" width="160" height="160" fill="#2B364A"/>
        <rect x="720" y="670" width="200" height="15" fill="#5D6D7E"/>
        <!-- Warm porch light -->
        <circle cx="820" cy="680" r="8" fill="#FFEAA7"/>
        <polygon points="780,685 860,685 910,840 730,840" fill="url(#lampBeam)" opacity="0.6"/>
        <!-- Carport / Pagar -->
        <rect x="630" y="700" width="100" height="140" fill="#1A2230" stroke="#333" stroke-width="2"/>
        <!-- Living Room Window -->
        <rect x="910" y="690" width="65" height="85" rx="2" fill="url(#windowGlow)"/>
        <line x1="910" y1="730" x2="975" y2="730" stroke="#222" stroke-width="2.5"/>
        <line x1="942" y1="690" x2="942" y2="775" stroke="#222" stroke-width="2.5"/>
      </g>

      <!-- HOUSE 3 (x: 1100 - 1540): Two-story Modern Perumahan -->
      <g id="house3">
        <rect x="1140" y="490" width="390" height="350" fill="#263238" stroke="#151C1F" stroke-width="3"/>
        <!-- Balcony upper floor -->
        <rect x="1120" y="475" width="420" height="15" fill="#455A64"/>
        <polygon points="1120,475 1330,420 1540,475" fill="#37474F"/>
        <!-- Upper Windows -->
        <rect x="1170" y="520" width="90" height="70" fill="url(#windowGlow)"/>
        <rect x="1380" y="520" width="110" height="70" fill="url(#windowGlow)"/>
        <!-- Ground Floor Gate / Garasi Besi -->
        <rect x="1160" y="680" width="140" height="160" fill="#37474F"/>
        <!-- Rolling door grooves -->
        <line x1="1160" y1="710" x2="1300" y2="710" stroke="#263238" stroke-width="2"/>
        <line x1="1160" y1="740" x2="1300" y2="740" stroke="#263238" stroke-width="2"/>
        <line x1="1160" y1="770" x2="1300" y2="770" stroke="#263238" stroke-width="2"/>
        <line x1="1160" y1="800" x2="1300" y2="800" stroke="#263238" stroke-width="2"/>
        <!-- Entrance door & light -->
        <rect x="1340" y="690" width="70" height="150" fill="#5D4037"/>
        <circle cx="1450" cy="685" r="7" fill="#FFEAA7"/>
        <polygon points="1420,685 1480,685 1520,840 1380,840" fill="url(#lampBeam)" opacity="0.6"/>
      </g>

      <!-- POS RONDA / POS KAMLING (x: 1640 - 1880) - Super iconic Indonesian housing detail! -->
      <g id="posRonda">
        <!-- Wooden Posts -->
        <rect x="1660" y="660" width="16" height="180" fill="#5D4037"/>
        <rect x="1840" y="660" width="16" height="180" fill="#5D4037"/>
        <!-- Bamboo Gazebo Floor (Bale-bale) -->
        <rect x="1640" y="770" width="230" height="20" fill="#8D6E63"/>
        <!-- Roof -->
        <polygon points="1620,660 1750,580 1880,660" fill="#795548"/>
        <!-- Kentongan Pos Ronda hanging! -->
        <rect x="1740" y="665" width="18" height="45" rx="5" fill="#D7CCC8" stroke="#5D4037" stroke-width="2"/>
        <line x1="1749" y1="675" x2="1749" y2="700" stroke="#3E2723" stroke-width="3"/>
        <rect x="1735" y="695" width="28" height="5" rx="2" fill="#8D6E63"/> <!-- Pemukul kentongan -->
        <!-- Wall Banner / Board -->
        <rect x="1690" y="725" width="120" height="35" fill="#FFF" stroke="#C0392B" stroke-width="2"/>
        <text x="1750" y="746" font-family="'Bungee', sans-serif" font-weight="bold" font-size="12" fill="#C0392B" text-anchor="middle">POS RONDA</text>
      </g>

      <!-- 4. TIANG LISTRIK PLN & CURVING CABLES (Seamless connecting x=0 and x=1920) -->
      <!-- Pole 1 at x=540, Pole 2 at x=1600 -->
      <g id="tiangListrik">
        <!-- Concrete Utility Pole 1 -->
        <rect x="540" y="320" width="18" height="520" fill="#546E7A" stroke="#37474F" stroke-width="2"/>
        <!-- Cross arms & Insulators -->
        <rect x="500" y="340" width="98" height="12" fill="#37474F"/>
        <rect x="510" y="325" width="8" height="15" fill="#ECEFF1"/>
        <rect x="545" y="325" width="8" height="15" fill="#ECEFF1"/>
        <rect x="580" y="325" width="8" height="15" fill="#ECEFF1"/>

        <!-- Concrete Utility Pole 2 -->
        <rect x="1600" y="320" width="18" height="520" fill="#546E7A" stroke="#37474F" stroke-width="2"/>
        <rect x="1560" y="340" width="98" height="12" fill="#37474F"/>
        <rect x="1570" y="325" width="8" height="15" fill="#ECEFF1"/>
        <rect x="1605" y="325" width="8" height="15" fill="#ECEFF1"/>
        <rect x="1640" y="325" width="8" height="15" fill="#ECEFF1"/>

        <!-- Seamless Cables: Ends at x=0 (y=380, 410) and x=1920 (y=380, 410) to loop perfectly! -->
        <path d="M0,380 Q270,440 514,335" stroke="#111" stroke-width="3.5" fill="none"/>
        <path d="M0,410 Q270,480 549,335" stroke="#111" stroke-width="3" fill="none"/>

        <path d="M549,335 Q1070,450 1574,335" stroke="#111" stroke-width="3.5" fill="none"/>
        <path d="M584,335 Q1070,480 1609,335" stroke="#111" stroke-width="3" fill="none"/>

        <path d="M1609,335 Q1760,420 1920,380" stroke="#111" stroke-width="3.5" fill="none"/>
        <path d="M1644,335 Q1760,450 1920,410" stroke="#111" stroke-width="3" fill="none"/>
      </g>

      <!-- 5. STREET LAMPS (LAMPU JALAN KOMPLEK) -->
      <!-- Lamp 1 at x=320, Lamp 2 at x=1060 -->
      <g id="streetLamps">
        <!-- Lamp 1 -->
        <path d="M310,840 L310,540 Q310,500 340,500 L370,500" stroke="#263238" stroke-width="8" fill="none"/>
        <path d="M360,500 L380,510 L350,510 Z" fill="#37474F"/>
        <circle cx="365" cy="512" r="6" fill="#FFF"/>
        <!-- Light cone -->
        <polygon points="350,515 380,515 480,840 250,840" fill="url(#lampBeam)"/>

        <!-- Lamp 2 -->
        <path d="M1060,840 L1060,540 Q1060,500 1090,500 L1120,500" stroke="#263238" stroke-width="8" fill="none"/>
        <path d="M1110,500 L1130,510 L1100,510 Z" fill="#37474F"/>
        <circle cx="1115" cy="512" r="6" fill="#FFF"/>
        <polygon points="1100,515 1130,515 1230,840 1000,840" fill="url(#lampBeam)"/>
      </g>

      <!-- 6. FOREGROUND: PAVING BLOCK SIDEWALK (y: 840 - 880) -->
      <rect x="0" y="840" width="1920" height="40" fill="#78909C" stroke="#455A64" stroke-width="2"/>
      <!-- Curb Bevel line -->
      <line x1="0" y1="844" x2="1920" y2="844" stroke="#B0BEC5" stroke-width="3"/>
      <!-- Vertical paving joints every 60px -->
      <g stroke="#546E7A" stroke-width="2" opacity="0.6">
        <path d="M60,840 L60,880 M120,840 L120,880 M180,840 L180,880 M240,840 L240,880 
                 M300,840 L300,880 M360,840 L360,880 M420,840 L420,880 M480,840 L480,880 
                 M540,840 L540,880 M600,840 L600,880 M660,840 L660,880 M720,840 L720,880 
                 M780,840 L780,880 M840,840 L840,880 M900,840 L900,880 M960,840 L960,880 
                 M1020,840 L1020,880 M1080,840 L1080,880 M1140,840 L1140,880 M1200,840 L1200,880 
                 M1260,840 L1260,880 M1320,840 L1320,880 M1380,840 L1380,880 M1440,840 L1440,880 
                 M1500,840 L1500,880 M1560,840 L1560,880 M1620,840 L1620,880 M1680,840 L1680,880 
                 M1740,840 L1740,880 M1800,840 L1800,880 M1860,840 L1860,880 M1920,840 L1920,880"/>
      </g>

      <!-- 7. ASPHALT ROAD (y: 880 - 1080) -->
      <rect x="0" y="880" width="1920" height="200" fill="#212121"/>
      <!-- Asphalt texture noise/gravel -->
      <line x1="0" y1="882" x2="1920" y2="882" stroke="#424242" stroke-width="4"/>

      <!-- DASHED WHITE ROAD LANE MARKINGS -->
      <!-- Seamless pattern: 160px dash, 160px gap = 320px period. 1920 is exactly divisible by 320 (6 cycles)! -->
      <g stroke="#FFF" stroke-width="12" stroke-linecap="round" opacity="0.8">
        <line x1="40" y1="970" x2="160" y2="970"/>
        <line x1="360" y1="970" x2="480" y2="970"/>
        <line x1="680" y1="970" x2="800" y2="970"/>
        <line x1="1000" y1="970" x2="1120" y2="970"/>
        <line x1="1320" y1="970" x2="1440" y2="970"/>
        <line x1="1640" y1="970" x2="1760" y2="970"/>
      </g>
    </svg>"""
    return svg


# ==============================================================================
# 3. RINTANGAN (OBSTACLES)
# ==============================================================================

# Rintangan Bawah 1: Tempat Sampah Komplek Terguling (Spilled trash can)
def get_obs_trash_svg():
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100%" height="100%">
      <defs>
        <linearGradient id="binGrad" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#FF6F00"/>
          <stop offset="100%" stop-color="#E65100"/>
        </linearGradient>
      </defs>
      <!-- Ground Shadow -->
      <ellipse cx="50" cy="88" rx="42" ry="7" fill="#000" opacity="0.4"/>
      
      <!-- Overturned Orange Trash Bin -->
      <g transform="translate(18, 48) rotate(-65)">
        <path d="M0,0 L42,-8 L38,40 L4,36 Z" fill="url(#binGrad)" stroke="#BF360C" stroke-width="2.5"/>
        <rect x="-3" y="-3" width="10" height="42" rx="2" fill="#D84315"/>
        <!-- Ribs on bin -->
        <line x1="12" y1="-2" x2="10" y2="38" stroke="#BF360C" stroke-width="2"/>
        <line x1="24" y1="-4" x2="22" y2="39" stroke="#BF360C" stroke-width="2"/>
        <!-- Recycle symbol -->
        <circle cx="20" cy="18" r="6" fill="none" stroke="#FFF" stroke-width="1.5"/>
      </g>

      <!-- Spilled Trash Can Lid -->
      <ellipse cx="78" cy="80" rx="14" ry="6" fill="#D84315" stroke="#BF360C" stroke-width="2" transform="rotate(25 78 80)"/>

      <!-- Spilled Garbage Items -->
      <!-- Black trash bag ripped -->
      <path d="M48,82 Q56,70 66,78 Q74,86 62,88 Q50,90 48,82 Z" fill="#212121" stroke="#000" stroke-width="1.5"/>
      <!-- Crushed soda can -->
      <path d="M72,83 L80,80 L84,86 L76,89 Z" fill="#E53935" stroke="#B71C1C" stroke-width="1"/>
      <!-- Banana peel -->
      <path d="M34,84 Q38,76 44,82 Q46,74 52,80" stroke="#FDD835" stroke-width="2.5" fill="none" stroke-linecap="round"/>
      <!-- Fish bone -->
      <line x1="56" y1="84" x2="68" y2="82" stroke="#FFF" stroke-width="1.8"/>
      <line x1="60" y1="81" x2="60" y2="85" stroke="#FFF" stroke-width="1.5"/>
      <line x1="64" y1="80" x2="64" y2="84" stroke="#FFF" stroke-width="1.5"/>
      <!-- Buzzing fly -->
      <circle cx="62" cy="65" r="1.5" fill="#111"/>
      <circle cx="68" cy="62" r="1.5" fill="#111"/>
    </svg>"""

# Rintangan Bawah 2: Anjing Penjaga Komplek Galak (Fierce Guard Dog barking)
def get_obs_dog_svg():
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100%" height="100%">
      <!-- Ground Shadow -->
      <ellipse cx="48" cy="90" rx="36" ry="6" fill="#000" opacity="0.4"/>

      <!-- Dog Body -->
      <g id="dog">
        <!-- Tail wagging / stiff up -->
        <path d="M80,56 Q92,42 86,34" stroke="#6D4C41" stroke-width="6" stroke-linecap="round" fill="none"/>

        <!-- Back Legs -->
        <path d="M68,62 Q78,74 74,88" stroke="#4E342E" stroke-width="7" stroke-linecap="round"/>
        <path d="M58,64 Q64,76 62,88" stroke="#6D4C41" stroke-width="7" stroke-linecap="round"/>

        <!-- Torso -->
        <ellipse cx="52" cy="60" rx="24" ry="16" fill="#6D4C41" stroke="#3E2723" stroke-width="2"/>

        <!-- Front Legs crouched/ready to pounce -->
        <path d="M42,66 L34,88" stroke="#4E342E" stroke-width="7" stroke-linecap="round"/>
        <path d="M34,66 L24,88" stroke="#6D4C41" stroke-width="7" stroke-linecap="round"/>

        <!-- Head & Snarl -->
        <g transform="translate(10, 30)">
          <!-- Ears alert back -->
          <polygon points="26,12 36,0 38,16" fill="#3E2723"/>
          <polygon points="18,14 24,2 28,16" fill="#4E342E"/>
          <!-- Head base -->
          <ellipse cx="22" cy="22" rx="14" ry="12" fill="#6D4C41" stroke="#3E2723" stroke-width="1.5"/>
          <!-- Red Spiked Collar -->
          <rect x="22" y="24" width="8" height="14" rx="2" fill="#E53935" transform="rotate(-30 24 28)"/>
          <circle cx="28" cy="28" r="1.5" fill="#FFF"/>
          <circle cx="25" cy="33" r="1.5" fill="#FFF"/>

          <!-- Muzzle open barking! -->
          <path d="M14,24 L0,20 L-4,32 L12,34 Z" fill="#4E342E"/>
          <!-- Wide open angry mouth -->
          <polygon points="0,22 10,24 8,32 -2,32" fill="#B71C1C"/>
          <!-- Sharp White Fangs -->
          <polygon points="1,22 3,27 5,22" fill="#FFF"/>
          <polygon points="7,22 9,27 11,22" fill="#FFF"/>
          <polygon points="2,32 4,28 6,32" fill="#FFF"/>

          <!-- Angry glowing eyes -->
          <polygon points="14,14 19,16 12,18" fill="#FFEB3B"/>
          <circle cx="15" cy="16" r="1.2" fill="#000"/>
          <!-- Black nose -->
          <circle cx="-2" cy="21" r="2.5" fill="#111"/>
        </g>

        <!-- BARK Sound wave graphics -->
        <path d="M8,40 Q2,44 8,48" stroke="#E53935" stroke-width="2.5" fill="none"/>
        <path d="M4,34 Q-4,44 4,54" stroke="#E53935" stroke-width="2" fill="none"/>
      </g>
    </svg>"""

# Rintangan Bawah 3: Pot Bunga Semen Warga (Garden flowerpot)
def get_obs_pot_svg():
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100%" height="100%">
      <!-- Ground Shadow -->
      <ellipse cx="50" cy="90" rx="34" ry="6" fill="#000" opacity="0.4"/>

      <!-- Terracotta / Ceramic Flowerpot -->
      <polygon points="24,56 76,56 68,88 32,88" fill="#D84315" stroke="#BF360C" stroke-width="2.5"/>
      <!-- Pot rim -->
      <rect x="20" y="48" width="60" height="12" rx="3" fill="#E64A19" stroke="#BF360C" stroke-width="2"/>
      <!-- Decorative flowerpot pattern -->
      <path d="M30,66 L70,66" stroke="#BF360C" stroke-width="2" stroke-dasharray="4,4"/>

      <!-- Lush Snake Plants (Lidah Mertua) & Flowers -->
      <g stroke="#1B5E20" stroke-width="1.5">
        <!-- Tall pointed leaves -->
        <path d="M50,50 Q48,15 50,4 Q52,15 50,50 Z" fill="#2E7D32"/>
        <path d="M50,10 L50,45" stroke="#FDD835" stroke-width="1.8"/> <!-- Yellow edge variegation -->

        <path d="M42,50 Q36,25 30,12 Q42,22 46,50 Z" fill="#388E3C"/>
        <path d="M58,50 Q64,25 70,14 Q58,22 54,50 Z" fill="#388E3C"/>

        <path d="M36,50 Q24,35 18,28 Q30,38 38,50 Z" fill="#4CAF50"/>
        <path d="M64,50 Q76,35 82,28 Q70,38 62,50 Z" fill="#4CAF50"/>
      </g>

      <!-- Blooming Red Flowers -->
      <circle cx="36" cy="36" r="6" fill="#E91E63"/>
      <circle cx="36" cy="36" r="2.5" fill="#FFEB3B"/>

      <circle cx="64" cy="34" r="6" fill="#E91E63"/>
      <circle cx="64" cy="34" r="2.5" fill="#FFEB3B"/>
    </svg>"""

# Rintangan Atas 1: Jemuran Baju Melintang (Clothesline with Daster & Clothes)
# Width 140, Height 100 (Suspended overhead, must duck/slide under)
def get_obs_clothesline_svg():
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 140 100" width="100%" height="100%">
      <!-- Suspension Wire / Rope hanging across -->
      <path d="M0,18 Q70,30 140,18" stroke="#E0E0E0" stroke-width="3" fill="none"/>

      <!-- Clothespins & Clothes hanging -->
      
      <!-- Item 1: Daster Ibu-ibu Motif Bunga/Batik (Indonesian house dress) -->
      <g transform="translate(18, 22)">
        <!-- Pegs -->
        <rect x="10" y="-3" width="3" height="7" fill="#8D6E63"/>
        <rect x="28" y="-3" width="3" height="7" fill="#8D6E63"/>
        <!-- Daster dress -->
        <path d="M8,4 L34,4 L44,56 Q20,62 0,56 Z" fill="#AD1457" stroke="#880E4F" stroke-width="1.5"/>
        <!-- Batik flower pattern dots -->
        <circle cx="16" cy="20" r="2" fill="#FFD54F"/>
        <circle cx="28" cy="24" r="2" fill="#FFD54F"/>
        <circle cx="20" cy="38" r="2" fill="#FFD54F"/>
        <circle cx="32" cy="42" r="2" fill="#FFD54F"/>
        <circle cx="12" cy="46" r="2" fill="#FFD54F"/>
      </g>

      <!-- Item 2: Kaos Oblong Bergaris (Striped T-Shirt) -->
      <g transform="translate(68, 24)">
        <!-- Pegs -->
        <rect x="12" y="-3" width="3" height="7" fill="#8D6E63"/>
        <rect x="36" y="-3" width="3" height="7" fill="#8D6E63"/>
        <!-- T-Shirt -->
        <path d="M8,4 L42,4 L50,18 L42,22 L38,48 L12,48 L8,22 L0,18 Z" fill="#0288D1" stroke="#01579B" stroke-width="1.5"/>
        <!-- Stripes -->
        <line x1="12" y1="20" x2="38" y2="20" stroke="#FFF" stroke-width="3"/>
        <line x1="12" y1="30" x2="38" y2="30" stroke="#FFF" stroke-width="3"/>
        <line x1="12" y1="40" x2="38" y2="40" stroke="#FFF" stroke-width="3"/>
      </g>

      <!-- Item 3: Celana Pendek / Handuk Kecil -->
      <g transform="translate(116, 20)">
        <rect x="6" y="-3" width="3" height="7" fill="#8D6E63"/>
        <rect x="18" y="-3" width="3" height="7" fill="#8D6E63"/>
        <rect x="4" y="4" width="18" height="34" rx="2" fill="#43A047" stroke="#2E7D32" stroke-width="1.5"/>
        <line x1="4" y1="32" x2="22" y2="32" stroke="#FFF" stroke-width="2"/>
      </g>
    </svg>"""

# Rintangan Atas 2: Kabel Listrik Melorot (Drooping electric cable with sparks)
def get_obs_cable_svg():
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 140 90" width="100%" height="100%">
      <!-- Main overhead fixture -->
      <rect x="6" y="0" width="12" height="24" fill="#37474F"/>
      <rect x="122" y="0" width="12" height="24" fill="#37474F"/>

      <!-- Thick low drooping black power cables -->
      <path d="M12,20 Q70,72 128,20" stroke="#111" stroke-width="6" fill="none"/>
      <path d="M12,24 Q70,78 128,24" stroke="#D32F2F" stroke-width="3.5" fill="none"/> <!-- Red live wire -->
      <path d="M12,18 Q70,66 128,18" stroke="#1976D2" stroke-width="3" fill="none"/> <!-- Blue wire -->

      <!-- Hanging warning tag -->
      <g transform="translate(60, 48)">
        <line x1="10" y1="0" x2="10" y2="8" stroke="#000" stroke-width="1.5"/>
        <polygon points="10,8 24,28 -4,28" fill="#FFEB3B" stroke="#F57F17" stroke-width="1.5"/>
        <text x="10" y="25" font-family="sans-serif" font-weight="black" font-size="12" fill="#000" text-anchor="middle">!</text>
      </g>

      <!-- Electric Sparks! -->
      <polygon points="76,64 84,60 80,68 88,66 78,76 80,70 74,72" fill="#FFF" stroke="#FFEB3B" stroke-width="1.5"/>
      <circle cx="82" cy="67" r="8" fill="#00E5FF" opacity="0.3"/>
    </svg>"""


# ==============================================================================
# 4. BARANG JARAHAN (LOOT / COLLECTIBLES)
# ==============================================================================

# Loot 1: Gepokan Uang Tunai Rupiah (Thick stack of cash)
def get_loot_money_svg():
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 80" width="100%" height="100%">
      <defs>
        <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
          <feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#FFD700" flood-opacity="0.8"/>
        </filter>
      </defs>
      <g filter="url(#glow)">
        <!-- Stack layer 1 -->
        <rect x="14" y="32" width="52" height="28" rx="3" fill="#B71C1C" transform="rotate(-6 40 46)"/>
        <!-- Stack layer 2 -->
        <rect x="14" y="30" width="52" height="28" rx="3" fill="#1B5E20" transform="rotate(4 40 44)"/>
        <!-- Top stack: Red Rp 100.000 bill -->
        <rect x="14" y="26" width="52" height="28" rx="3" fill="#E53935" stroke="#B71C1C" stroke-width="1.8"/>
        <!-- Banknote details -->
        <rect x="18" y="30" width="44" height="20" rx="1.5" fill="none" stroke="#FFCDD2" stroke-width="1"/>
        <circle cx="40" cy="40" r="6" fill="#FFCDD2" opacity="0.6"/>
        <text x="22" y="38" font-family="sans-serif" font-weight="bold" font-size="6" fill="#FFF">100k</text>
        <text x="58" y="47" font-family="sans-serif" font-weight="bold" font-size="6" fill="#FFF" text-anchor="end">100k</text>
        <!-- White paper bundle band -->
        <rect x="35" y="26" width="10" height="28" fill="#FFF" stroke="#BDBDBD" stroke-width="0.8"/>
        
        <!-- Golden sparkles -->
        <polygon points="12,18 14,14 18,12 14,10 12,6 10,10 6,12 10,14" fill="#FFD700"/>
        <polygon points="68,22 70,18 74,16 70,14 68,10 66,14 62,16 66,18" fill="#FFD700"/>
        <polygon points="62,60 63,57 66,56 63,55 62,52 61,55 58,56 61,57" fill="#FFD700"/>
      </g>
    </svg>"""

# Loot 2: Tabung Gas LPG 3Kg ("Gas Melon" Ikonik)
def get_loot_gas_svg():
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 80" width="100%" height="100%">
      <defs>
        <linearGradient id="gasGreen" x1="0%" y1="0%" x2="100%" y2="0%">
          <stop offset="0%" stop-color="#2E7D32"/>
          <stop offset="35%" stop-color="#4CAF50"/>
          <stop offset="70%" stop-color="#66BB6A"/>
          <stop offset="100%" stop-color="#1B5E20"/>
        </linearGradient>
        <filter id="goldGlow">
          <feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#76FF03" flood-opacity="0.6"/>
        </filter>
      </defs>
      <g filter="url(#goldGlow)">
        <!-- Top Collar / Handle Ring -->
        <rect x="26" y="16" width="28" height="14" rx="3" fill="#43A047" stroke="#1B5E20" stroke-width="2"/>
        <rect x="32" y="20" width="16" height="6" rx="2" fill="#111"/> <!-- Handle grip opening -->
        <!-- Brass valve nozzle in center -->
        <rect x="37" y="12" width="6" height="6" fill="#FFD54F" stroke="#F57F17" stroke-width="1"/>
        <circle cx="40" cy="11" r="3" fill="#D32F2F"/> <!-- Red safety cap -->

        <!-- Main Cylinder Body (Melon shape) -->
        <ellipse cx="40" cy="46" rx="20" ry="22" fill="url(#gasGreen)" stroke="#1B5E20" stroke-width="2.2"/>
        <!-- Weld seam line -->
        <line x1="20" y1="46" x2="60" y2="46" stroke="#1B5E20" stroke-width="2.5"/>

        <!-- White stencil print: "3 KG" & "LPG" -->
        <rect x="28" y="32" width="24" height="10" rx="1" fill="#FFF" opacity="0.9"/>
        <text x="40" y="40" font-family="'Bungee', Impact, sans-serif" font-weight="bold" font-size="8" fill="#1B5E20" text-anchor="middle">3 KG</text>
        <text x="40" y="58" font-family="sans-serif" font-weight="bold" font-size="7" fill="#FFF" text-anchor="middle">PERTAMINA</text>

        <!-- Bottom Ring Stand -->
        <rect x="25" y="64" width="30" height="7" rx="2" fill="#2E7D32" stroke="#1B5E20" stroke-width="2"/>
        <line x1="30" y1="67" x2="50" y2="67" stroke="#1B5E20" stroke-width="2"/>

        <!-- Sparkles -->
        <polygon points="18,22 19,19 22,18 19,17 18,14 17,17 14,18 17,19" fill="#FFEB3B"/>
        <polygon points="62,28 63,25 66,24 63,23 62,20 61,23 58,24 61,25" fill="#FFEB3B"/>
      </g>
    </svg>"""

# Loot 3: Kantong Emas & Permata (Jewelry Pouch)
def get_loot_gold_svg():
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 80" width="100%" height="100%">
      <defs>
        <radialGradient id="rubyGlow" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stop-color="#FF5252"/>
          <stop offset="100%" stop-color="#B71C1C"/>
        </radialGradient>
        <filter id="pouchGlow">
          <feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#FFD700" flood-opacity="0.9"/>
        </filter>
      </defs>
      <g filter="url(#pouchGlow)">
        <!-- Red Velvet Drawstring Bag -->
        <path d="M22,34 Q20,68 40,70 Q60,68 58,34 Q40,38 22,34 Z" fill="url(#rubyGlow)" stroke="#7F0000" stroke-width="2"/>
        <!-- Pouch ruffled top -->
        <path d="M26,34 Q24,24 20,20 Q40,24 60,20 Q56,24 54,34 Z" fill="#D32F2F" stroke="#7F0000" stroke-width="1.8"/>
        <!-- Golden tied rope -->
        <ellipse cx="40" cy="34" rx="16" ry="3.5" fill="none" stroke="#FFD700" stroke-width="3"/>
        <circle cx="36" cy="38" r="3" fill="#FFD700"/>
        <circle cx="44" cy="39" r="3" fill="#FFD700"/>

        <!-- Shiny Diamond & Gold Coins overflowing -->
        <!-- Gold Coin 1 -->
        <circle cx="32" cy="24" r="7" fill="#FFD700" stroke="#FF8F00" stroke-width="1.5"/>
        <text x="32" y="27" font-family="sans-serif" font-weight="bold" font-size="7" fill="#FF8F00" text-anchor="middle">$</text>
        <!-- Gold Coin 2 -->
        <circle cx="48" cy="26" r="6.5" fill="#FFD700" stroke="#FF8F00" stroke-width="1.5"/>
        <!-- Sparkling Blue Diamond -->
        <polygon points="40,14 47,20 40,28 33,20" fill="#00E5FF" stroke="#00B0FF" stroke-width="1.5"/>
        <polygon points="40,14 44,20 40,28 36,20" fill="#E0F7FA"/>

        <!-- Sparkles -->
        <polygon points="16,16 18,12 22,10 18,8 16,4 14,8 10,10 14,12" fill="#FFD700"/>
        <polygon points="66,18 67,15 70,14 67,13 66,10 65,13 62,14 65,15" fill="#FFD700"/>
      </g>
    </svg>"""


# ==============================================================================
# 5. PENGEJAR & EFEK (CHASER & EFFECTS)
# ==============================================================================

# Pak Hansip / Satpam Komplek in hot pursuit!
def get_hansip_svg():
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 130 130" width="100%" height="100%">
      <defs>
        <linearGradient id="torchBeam" x1="0%" y1="50%" x2="100%" y2="50%">
          <stop offset="0%" stop-color="#FFF" stop-opacity="0.9"/>
          <stop offset="30%" stop-color="#FFEAA7" stop-opacity="0.6"/>
          <stop offset="100%" stop-color="#FFEAA7" stop-opacity="0.0"/>
        </linearGradient>
      </defs>

      <!-- FLASHLIGHT CONE OF LIGHT BEAMING FORWARD! -->
      <polygon points="86,64 130,40 130,90 86,68" fill="url(#torchBeam)"/>

      <!-- Hansip Running Group -->
      <g id="hansip-chase">
        <!-- Back Arm holding Wooden Baton (Pentungan) -->
        <path d="M48,56 L32,46 L18,34" stroke="#8D6E63" stroke-width="7" stroke-linecap="round"/>
        <!-- Baton strap -->
        <circle cx="34" cy="48" r="4.5" fill="#3E2723"/>

        <!-- Legs in running sprint -->
        <path d="M50,82 Q40,94 30,106" stroke="#1B382B" stroke-width="10" stroke-linecap="round"/>
        <path d="M30,106 L20,118" stroke="#1B382B" stroke-width="9" stroke-linecap="round"/>
        <path d="M14,116 L28,118 L26,125 L10,123 Z" fill="#212121" stroke="#000" stroke-width="1.5"/>

        <path d="M60,82 Q74,92 84,104" stroke="#2D5A43" stroke-width="10" stroke-linecap="round"/>
        <path d="M84,104 L94,114" stroke="#2D5A43" stroke-width="9" stroke-linecap="round"/>
        <path d="M90,112 L104,116 L102,123 L88,120 Z" fill="#212121" stroke="#000" stroke-width="1.5"/>

        <!-- Torso: Linmas Green Uniform -->
        <path d="M46,48 L72,50 L68,84 L44,82 Z" fill="#2D5A43" stroke="#1B382B" stroke-width="2"/>
        <!-- Pockets & Buttons -->
        <rect x="50" y="56" width="8" height="9" fill="#1B382B" rx="1"/>
        <rect x="60" y="56" width="8" height="9" fill="#1B382B" rx="1"/>
        <!-- Black Duty Belt -->
        <rect x="43" y="78" width="27" height="7" fill="#111"/>
        <rect x="52" y="77" width="8" height="9" fill="none" stroke="#FFD700" stroke-width="2"/>

        <!-- Front Arm: Holding Heavy Flashlight Forward! -->
        <path d="M66,54 L80,62 L86,65" stroke="#2D5A43" stroke-width="8" stroke-linecap="round"/>
        <!-- Heavy Duty Flashlight (Senter) -->
        <rect x="80" y="60" width="16" height="8" rx="2" fill="#37474F"/>
        <polygon points="94,57 98,55 98,73 94,71" fill="#455A64"/>
        <ellipse cx="98" cy="64" rx="2" ry="9" fill="#FFF"/>

        <!-- Head & Linmas Cap -->
        <rect x="53" y="38" width="10" height="11" fill="#D7A17C"/>
        <ellipse cx="60" cy="30" rx="13" ry="12" fill="#D7A17C"/>
        <!-- Fierce moustache & Open shouting mouth -->
        <path d="M54,34 Q60,32 66,34" stroke="#212121" stroke-width="3" fill="none"/>
        <ellipse cx="61" cy="38" rx="4" ry="3.5" fill="#B71C1C"/>
        <!-- Linmas Uniform Cap -->
        <path d="M46,24 C46,12 74,10 74,24 Z" fill="#2D5A43" stroke="#1B382B" stroke-width="1.5"/>
        <polygon points="56,22 84,24 74,27 48,27" fill="#1B382B"/> <!-- Visor/Brim -->
        <!-- Gold Linmas badge on cap -->
        <polygon points="60,16 63,20 60,22 57,20" fill="#FFD700"/>

        <!-- Whistle in mouth! -->
        <rect x="64" y="36" width="8" height="3" fill="#B0BEC5"/>
        <circle cx="73" cy="37" r="3" fill="#B0BEC5"/>

        <!-- PRIIIT! Sound Waves -->
        <text x="82" y="32" font-family="'Bungee', sans-serif" font-weight="bold" font-size="10" fill="#FF1744">PRIIIT!!</text>
      </g>
    </svg>"""

# Efek Tertangkap / BUSTED! Comic Burst
def get_effect_busted_svg():
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 160" width="100%" height="100%">
      <!-- Comic Action Burst (Explosion style) -->
      <polygon points="80,10 95,50 135,25 120,65 160,75 125,95 150,135 105,120 95,160 75,125 35,150 50,110 10,95 45,75 20,35 65,50" 
               fill="#FF1744" stroke="#B71C1C" stroke-width="4"/>
      <polygon points="80,24 92,54 122,35 110,66 142,74 114,90 134,122 98,110 90,142 74,114 42,134 54,102 24,90 52,74 34,42 68,54" 
               fill="#FFD600"/>

      <!-- Big bold text: TERCIDUK! -->
      <text x="80" y="80" font-family="'Bungee', Impact, sans-serif" font-weight="black" font-size="20" fill="#FFF" stroke="#000" stroke-width="3" text-anchor="middle">TERCIDUK!</text>
      <text x="80" y="104" font-family="'Bungee', Impact, sans-serif" font-weight="black" font-size="12" fill="#D50000" stroke="#000" stroke-width="1.5" text-anchor="middle">WOY MALING!!</text>
    </svg>"""


# ==============================================================================
# MAIN ASSET GENERATOR
# ==============================================================================

if __name__ == "__main__":
    base_dir = r"d:\SEMARANG\SEMESTER 1\Pemrograman I\PROJECT GAME\game\images"
    
    # 1. Thief
    create_svg(os.path.join(base_dir, "thief", "run1.svg"), get_thief_svg("run1"))
    create_svg(os.path.join(base_dir, "thief", "run2.svg"), get_thief_svg("run2"))
    create_svg(os.path.join(base_dir, "thief", "run3.svg"), get_thief_svg("run3"))
    create_svg(os.path.join(base_dir, "thief", "run4.svg"), get_thief_svg("run2")) # run4 reuses passing
    create_svg(os.path.join(base_dir, "thief", "jump.svg"), get_thief_svg("jump"))
    create_svg(os.path.join(base_dir, "thief", "slide.svg"), get_thief_svg("slide"))
    create_svg(os.path.join(base_dir, "thief", "caught.svg"), get_thief_svg("caught"))

    # 2. Background
    create_svg(os.path.join(base_dir, "background", "bg_komplek.svg"), get_komplek_bg_svg())

    # 3. Obstacles
    create_svg(os.path.join(base_dir, "obstacle", "obs_trash.svg"), get_obs_trash_svg())
    create_svg(os.path.join(base_dir, "obstacle", "obs_dog.svg"), get_obs_dog_svg())
    create_svg(os.path.join(base_dir, "obstacle", "obs_pot.svg"), get_obs_pot_svg())
    create_svg(os.path.join(base_dir, "obstacle", "obs_clothesline.svg"), get_obs_clothesline_svg())
    create_svg(os.path.join(base_dir, "obstacle", "obs_cable.svg"), get_obs_cable_svg())

    # 4. Loot / Collectibles
    create_svg(os.path.join(base_dir, "loot", "loot_money.svg"), get_loot_money_svg())
    create_svg(os.path.join(base_dir, "loot", "loot_gas.svg"), get_loot_gas_svg())
    create_svg(os.path.join(base_dir, "loot", "loot_gold.svg"), get_loot_gold_svg())

    # 5. Chaser & Effects
    create_svg(os.path.join(base_dir, "chaser", "hansip.svg"), get_hansip_svg())
    create_svg(os.path.join(base_dir, "chaser", "busted.svg"), get_effect_busted_svg())

    print("\nALL ASSETS GENERATED SUCCESSFULLY!")
