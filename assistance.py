# assistance.py
# Post-typhoon government assistance programs in the Philippines
# All information sourced from official government agency websites

ASSISTANCE_PROGRAMS = {
    "dswd": {
        "name": "DSWD — Ayuda sa Kalamidad (Disaster Assistance)",
        "description": (
            "Ang DSWD ay nagbibigay ng agarang tulong pinansyal at pagkain "
            "sa mga pamilyang naapektuhan ng kalamidad."
        ),
        "description_en": (
            "DSWD provides immediate financial assistance and food packs "
            "to families affected by disasters."
        ),
        "amount": "₱5,000 – ₱10,000 (Family Food Packs + Cash Assistance)",
        "who_can_apply": (
            "Lahat ng pamilyang naapektuhan ng kalamidad, "
            "lalo na ang mga nangangailangan (4Ps, senior citizens, PWD)."
        ),
        "how_to_apply": [
            "Pumunta sa inyong lokal na DSWD Field Office o sa barangay hall",
            "Magdala ng valid ID (kahit photocopy)",
            "Magdala ng proof of residency (barangay certificate o utility bill)",
            "Mag-fill out ng DSWD Disaster Assistance Form",
            "Maghintay ng assessment — karaniwang 1-3 araw ang processing",
        ],
        "how_to_apply_en": [
            "Go to your local DSWD Field Office or barangay hall",
            "Bring a valid ID (photocopy accepted)",
            "Bring proof of residency (barangay certificate or utility bill)",
            "Fill out the DSWD Disaster Assistance Form",
            "Wait for assessment — usually processed within 1-3 days",
        ],
        "hotline": "DSWD Hotline: 8-951-2803 | Text: 0917-167-3931",
        "website": "https://www.dswd.gov.ph",
        "tip": "Huwag mahiyang humingi ng tulong — ito ang karapatan ninyo bilang mamamayan.",
    },
    "malasakit": {
        "name": "Malasakit Center — PhilHealth + PCSO + DSWD Medical Assistance",
        "description": (
            "Ang Malasakit Center ay isang one-stop-shop para sa libreng "
            "medikal na tulong mula sa PhilHealth, PCSO, at DSWD."
        ),
        "description_en": (
            "Malasakit Center is a one-stop-shop for free medical assistance "
            "combining PhilHealth, PCSO, and DSWD."
        ),
        "amount": "Covers hospitalization costs not covered by PhilHealth",
        "who_can_apply": (
            "Sinumang mahirap na pasyenteng nangangailangan ng medikal na tulong, "
            "lalo na ang mga naospital dahil sa kalamidad."
        ),
        "how_to_apply": [
            "Pumunta sa Malasakit Center sa pinakamalapit na government hospital",
            "Magdala ng PhilHealth ID o MDR (Member Data Record)",
            "Magdala ng valid ID at hospital billing statement",
            "Ang Malasakit Center staff ang mag-aasikaso ng lahat ng papeles",
        ],
        "how_to_apply_en": [
            "Go to the Malasakit Center at the nearest government hospital",
            "Bring PhilHealth ID or MDR (Member Data Record)",
            "Bring valid ID and hospital billing statement",
            "Malasakit Center staff will process all paperwork for you",
        ],
        "hotline": "PCSO: 8-727-3453 | PhilHealth: 8441-7442",
        "website": "https://malasakitcenter.doh.gov.ph",
        "tip": (
            "Nasa loob mismo ng ospital ang Malasakit Center — "
            "hanapin lang ang counter na may karatulang 'Malasakit Center'."
        ),
    },
    "sss": {
        "name": "SSS — Calamity Loan Assistance Program (CLAP)",
        "description": (
            "Ang SSS ay nagbibigay ng mababang-interes na pautang "
            "sa mga miyembro na naapektuhan ng kalamidad."
        ),
        "description_en": (
            "SSS provides low-interest loans to members "
            "affected by calamities."
        ),
        "amount": "Up to 1 month salary credit (minimum ₱5,000)",
        "who_can_apply": (
            "SSS members na nasa declared calamity area, "
            "aktibo ang kontribusyon, at may hindi bababa sa 36 na kontribusyon."
        ),
        "how_to_apply": [
            "I-check kung ang inyong lugar ay nasa declared calamity area",
            "Mag-log in sa My.SSS portal (online.sss.gov.ph)",
            "Pumunta sa 'E-Services' → 'Apply for Calamity Loan'",
            "I-fill out ang application at i-submit",
            "O pumunta sa pinakamalapit na SSS branch na may valid ID",
        ],
        "how_to_apply_en": [
            "Check if your area is under a declared calamity",
            "Log in to My.SSS portal (online.sss.gov.ph)",
            "Go to 'E-Services' → 'Apply for Calamity Loan'",
            "Fill out and submit the application",
            "Or visit the nearest SSS branch with valid ID",
        ],
        "hotline": "SSS Hotline: 1455 | Email: member_relations@sss.gov.ph",
        "website": "https://www.sss.gov.ph",
        "tip": (
            "Kailangan muna ng official calamity declaration mula sa NDRRMC "
            "o lokal na gobyerno bago maaprubahan ang loan."
        ),
    },
    "gsis": {
        "name": "GSIS — Emergency Loan for Government Employees",
        "description": (
            "Ang GSIS ay nagbibigay ng emergency loan sa mga government employees "
            "na naapektuhan ng kalamidad."
        ),
        "description_en": (
            "GSIS provides emergency loans to government employees "
            "affected by calamities."
        ),
        "amount": "Up to ₱40,000 at 6% interest per annum",
        "who_can_apply": (
            "Aktibong GSIS members (government employees) "
            "na nasa declared calamity area."
        ),
        "how_to_apply": [
            "Pumunta sa pinakamalapit na GSIS branch o kausapin ang HR ng inyong ahensya",
            "Magdala ng GSIS UMID card o eCard",
            "I-fill out ang GSIS Calamity Loan Application Form",
        ],
        "how_to_apply_en": [
            "Go to nearest GSIS branch or contact your agency HR",
            "Bring GSIS UMID card or eCard",
            "Fill out the GSIS Calamity Loan Application Form",
        ],
        "hotline": "GSIS Hotline: 8847-4747",
        "website": "https://www.gsis.gov.ph",
        "tip": "Para sa mga private employees, ang SSS ang katumbas na programa.",
    },
    "philhealth": {
        "name": "PhilHealth — Z Package and Catastrophic Coverage",
        "description": (
            "Ang PhilHealth ay nagbibigay ng coverage para sa hospitalization "
            "at medikal na pangangailangan dahil sa kalamidad."
        ),
        "description_en": (
            "PhilHealth covers hospitalization and medical needs "
            "arising from calamity-related injuries and illnesses."
        ),
        "amount": "Coverage depends on package — up to full hospitalization cost",
        "who_can_apply": "Lahat ng aktibong PhilHealth members at kanilang dependents.",
        "how_to_apply": [
            "Sabihin sa ospital na PhilHealth member kayo bago mag-admit",
            "Ipakita ang PhilHealth ID o MDR",
            "Ang ospital ang mag-aasikaso ng PhilHealth claims",
            "Para sa mga walang PhilHealth — maaaring mag-enroll bilang Indigent Member sa barangay",
        ],
        "how_to_apply_en": [
            "Inform the hospital you are a PhilHealth member before admission",
            "Present PhilHealth ID or MDR",
            "Hospital will process PhilHealth claims on your behalf",
            "Without PhilHealth — you may enroll as Indigent Member through your barangay",
        ],
        "hotline": "PhilHealth: 8441-7442 | CARES: 1-800-10-441-7444 (toll-free)",
        "website": "https://www.philhealth.gov.ph",
        "tip": (
            "Kahit walang PhilHealth card — pwedeng i-print ang MDR online "
            "sa philhealth.gov.ph gamit ang inyong PhilHealth number."
        ),
    },
}


def get_assistance_context() -> str:
    """
    Returns a formatted string of all assistance programs
    to inject into the agent's context when post-typhoon help is detected.
    """
    lines = [
        "POST-TYPHOON GOVERNMENT ASSISTANCE PROGRAMS IN THE PHILIPPINES:",
        "Use this information to guide the user step by step.\n",
    ]

    for key, program in ASSISTANCE_PROGRAMS.items():
        lines.append(f"=== {program['name']} ===")
        lines.append(f"Amount: {program['amount']}")
        lines.append(f"Who can apply: {program['who_can_apply']}")
        lines.append("How to apply:")
        for step in program["how_to_apply_en"]:
            lines.append(f"  {step}")
        lines.append(f"Hotline: {program['hotline']}")
        lines.append(f"Tip: {program['tip']}")
        lines.append("")

    lines.append("Always remind the user: Huwag mahiyang humingi ng tulong — ito ang karapatan nila.")
    return "\n".join(lines)


def detect_assistance_intent(question: str) -> bool:
    """
    Returns True if the user's question is likely about
    post-typhoon assistance or relief.
    """
    keywords = [
        # Filipino
        "tulong", "ayuda", "pera", "pautang", "loan", "dswd", "malasakit",
        "sss", "gsis", "philhealth", "nawasak", "nasira", "naapektuhan",
        "bahay", "ospital", "medikal", "sakuna", "kalamidad", "relief",
        "assistance", "claim", "apply", "application", "benefit",
        # English
        "help", "aid", "financial", "destroyed", "damaged", "hospital",
        "medical", "fund", "money", "government", "benefit", "support",
        "compensation", "reimburse",
    ]
    question_lower = question.lower()
    return any(kw in question_lower for kw in keywords)
