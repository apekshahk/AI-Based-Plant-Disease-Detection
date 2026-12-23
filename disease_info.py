"""
disease_info.py
---------------
Maps PlantVillage class names to human-readable disease information
including description and prevention/treatment recommendations.

The keys match the folder names in the PlantVillage dataset exactly.
"""

DISEASE_INFO = {
    # ── Apple ──────────────────────────────────────────────────────────────
    "Apple___Apple_scab": {
        "display_name": "Apple – Apple Scab",
        "plant": "Apple",
        "description": (
            "Apple scab is a common fungal disease caused by Venturia inaequalis. "
            "It produces olive-green to brown lesions on leaves, fruit, and stems, "
            "leading to premature leaf drop and disfigured fruit."
        ),
        "prevention": [
            "Apply fungicides (captan, myclobutanil) during wet spring weather.",
            "Remove and destroy fallen leaves in autumn to reduce fungal spores.",
            "Plant scab-resistant apple varieties where possible.",
            "Prune trees to improve air circulation and reduce humidity.",
        ],
    },
    "Apple___Black_rot": {
        "display_name": "Apple – Black Rot",
        "plant": "Apple",
        "description": (
            "Black rot, caused by Botryosphaeria obtusa, affects leaves, fruit, and "
            "bark. Infected fruit develop brown rings that eventually turn the whole "
            "fruit black and mummified."
        ),
        "prevention": [
            "Prune out dead or cankered wood and destroy it.",
            "Apply protective fungicide sprays from pink bud stage through harvest.",
            "Remove mummified fruit from trees and the ground.",
            "Maintain good tree nutrition and avoid mechanical injuries.",
        ],
    },
    "Apple___Cedar_apple_rust": {
        "display_name": "Apple – Cedar Apple Rust",
        "plant": "Apple",
        "description": (
            "Cedar apple rust (Gymnosporangium juniperi-virginianae) causes bright "
            "orange-yellow spots on leaves and fruit. The disease requires both apple "
            "and eastern red cedar to complete its life cycle."
        ),
        "prevention": [
            "Remove nearby cedar/juniper trees if feasible.",
            "Apply fungicides (myclobutanil, mancozeb) from pink bud to petal fall.",
            "Plant rust-resistant apple cultivars.",
        ],
    },
    "Apple___healthy": {
        "display_name": "Apple – Healthy",
        "plant": "Apple",
        "description": "The apple leaf appears healthy with no visible signs of disease.",
        "prevention": [
            "Continue regular monitoring and balanced fertilisation.",
            "Maintain proper irrigation and pruning practices.",
        ],
    },

    # ── Blueberry ──────────────────────────────────────────────────────────
    "Blueberry___healthy": {
        "display_name": "Blueberry – Healthy",
        "plant": "Blueberry",
        "description": "The blueberry leaf appears healthy with no visible signs of disease.",
        "prevention": [
            "Monitor regularly for pests and fungal issues.",
            "Maintain soil pH between 4.5 and 5.5 for optimal plant health.",
        ],
    },

    # ── Cherry ─────────────────────────────────────────────────────────────
    "Cherry_(including_sour)___Powdery_mildew": {
        "display_name": "Cherry – Powdery Mildew",
        "plant": "Cherry",
        "description": (
            "Powdery mildew (Podosphaera clandestina) appears as white powdery "
            "patches on young leaves, shoots, and fruit. Severe infections can cause "
            "leaf distortion and reduced fruit quality."
        ),
        "prevention": [
            "Apply sulphur-based or systemic fungicides early in the season.",
            "Prune infected shoots immediately and destroy them.",
            "Avoid excessive nitrogen fertilisation which promotes tender growth.",
            "Ensure good air circulation through proper spacing and pruning.",
        ],
    },
    "Cherry_(including_sour)___healthy": {
        "display_name": "Cherry – Healthy",
        "plant": "Cherry",
        "description": "The cherry leaf appears healthy with no visible signs of disease.",
        "prevention": [
            "Keep up routine pruning and balanced nutrition.",
        ],
    },

    # ── Corn (Maize) ───────────────────────────────────────────────────────
    "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot": {
        "display_name": "Corn – Gray Leaf Spot",
        "plant": "Corn",
        "description": (
            "Gray leaf spot, caused by Cercospora zeae-maydis, produces rectangular "
            "tan to grey lesions with distinct parallel margins that run between leaf "
            "veins. Severe outbreaks can cause significant yield loss."
        ),
        "prevention": [
            "Rotate crops — avoid planting corn after corn.",
            "Till crop residue to reduce fungal inoculum.",
            "Plant tolerant or resistant hybrids.",
            "Apply foliar fungicides (strobilurins, triazoles) at early disease onset.",
        ],
    },
    "Corn_(maize)___Common_rust_": {
        "display_name": "Corn – Common Rust",
        "plant": "Corn",
        "description": (
            "Common rust (Puccinia sorghi) produces brick-red to brown pustules "
            "scattered across both leaf surfaces. Heavy infections cause premature "
            "leaf death and reduced grain fill."
        ),
        "prevention": [
            "Grow rust-resistant hybrid varieties.",
            "Apply fungicides (propiconazole, azoxystrobin) if rust appears early.",
            "Scout fields regularly, especially during cool, humid conditions.",
        ],
    },
    "Corn_(maize)___Northern_Leaf_Blight": {
        "display_name": "Corn – Northern Leaf Blight",
        "plant": "Corn",
        "description": (
            "Northern leaf blight (Exserohilum turcicum) causes large, cigar-shaped "
            "grey-green lesions that turn tan with age. The disease thrives in cool, "
            "moist weather and can severely reduce yield."
        ),
        "prevention": [
            "Use resistant hybrids — most effective control measure.",
            "Rotate crops and till residue to reduce spore load.",
            "Apply fungicides when lesions first appear on lower leaves.",
        ],
    },
    "Corn_(maize)___healthy": {
        "display_name": "Corn – Healthy",
        "plant": "Corn",
        "description": "The corn leaf appears healthy with no visible signs of disease.",
        "prevention": [
            "Maintain balanced soil fertility and regular scouting.",
        ],
    },

    # ── Grape ──────────────────────────────────────────────────────────────
    "Grape___Black_rot": {
        "display_name": "Grape – Black Rot",
        "plant": "Grape",
        "description": (
            "Grape black rot (Guignardia bidwellii) causes tan lesions with dark "
            "borders on leaves and mummifies berries, turning them hard and black."
        ),
        "prevention": [
            "Apply fungicides (myclobutanil, mancozeb) from bud break through veraison.",
            "Remove mummified berries and infected canes during dormant pruning.",
            "Train vines to improve airflow and reduce leaf wetness duration.",
        ],
    },
    "Grape___Esca_(Black_Measles)": {
        "display_name": "Grape – Esca (Black Measles)",
        "plant": "Grape",
        "description": (
            "Esca is a complex wood disease causing tiger-stripe leaf symptoms, "
            "berry spotting (measles), and internal wood decay. It is associated "
            "with several fungal pathogens including Phaeomoniella chlamydospora."
        ),
        "prevention": [
            "Protect pruning wounds with fungicide or wound sealants.",
            "Prune during dry weather to reduce infection risk.",
            "Remove and destroy severely infected vines.",
            "Avoid large pruning wounds; use double pruning techniques.",
        ],
    },
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)": {
        "display_name": "Grape – Leaf Blight",
        "plant": "Grape",
        "description": (
            "Isariopsis leaf spot (Pseudocercospora vitis) produces dark brown spots "
            "with a yellow halo on upper leaf surfaces, causing early defoliation "
            "and weakening the vine."
        ),
        "prevention": [
            "Apply copper-based or systemic fungicides preventively.",
            "Ensure good canopy management to reduce humidity.",
            "Collect and destroy fallen infected leaves.",
        ],
    },
    "Grape___healthy": {
        "display_name": "Grape – Healthy",
        "plant": "Grape",
        "description": "The grape leaf appears healthy with no visible signs of disease.",
        "prevention": [
            "Continue routine canopy management and balanced fertilisation.",
        ],
    },

    # ── Orange ─────────────────────────────────────────────────────────────
    "Orange___Haunglongbing_(Citrus_greening)": {
        "display_name": "Orange – Citrus Greening (HLB)",
        "plant": "Orange",
        "description": (
            "Huanglongbing (HLB), also known as citrus greening, is caused by the "
            "bacterium Candidatus Liberibacter and spread by the Asian citrus psyllid. "
            "Symptoms include blotchy mottled leaves, lopsided bitter fruit, and "
            "eventual tree death. There is currently no cure."
        ),
        "prevention": [
            "Control the Asian citrus psyllid vector with insecticides.",
            "Remove and destroy infected trees immediately to prevent spread.",
            "Use certified disease-free nursery stock.",
            "Quarantine new plant material before introducing it to the orchard.",
        ],
    },

    # ── Peach ──────────────────────────────────────────────────────────────
    "Peach___Bacterial_spot": {
        "display_name": "Peach – Bacterial Spot",
        "plant": "Peach",
        "description": (
            "Bacterial spot (Xanthomonas arboricola pv. pruni) causes water-soaked "
            "lesions on leaves that turn angular and dark, often falling out to leave "
            "a shot-hole appearance. Fruit develop sunken, scabby spots."
        ),
        "prevention": [
            "Apply copper bactericides starting at bud swell.",
            "Avoid overhead irrigation to reduce leaf wetness.",
            "Plant resistant or tolerant varieties.",
            "Prune to improve air circulation within the canopy.",
        ],
    },
    "Peach___healthy": {
        "display_name": "Peach – Healthy",
        "plant": "Peach",
        "description": "The peach leaf appears healthy with no visible signs of disease.",
        "prevention": [
            "Monitor regularly and maintain proper irrigation.",
        ],
    },

    # ── Bell Pepper ────────────────────────────────────────────────────────
    "Pepper,_bell___Bacterial_spot": {
        "display_name": "Bell Pepper – Bacterial Spot",
        "plant": "Bell Pepper",
        "description": (
            "Bacterial spot (Xanthomonas campestris pv. vesicatoria) creates small, "
            "water-soaked lesions that turn brown with yellow halos on leaves, and "
            "raised, scabby spots on fruit."
        ),
        "prevention": [
            "Use certified disease-free seed and transplants.",
            "Apply copper-based bactericides preventively.",
            "Rotate crops — avoid planting peppers or tomatoes in the same spot for 2–3 years.",
            "Avoid working in the field when foliage is wet.",
        ],
    },
    "Pepper,_bell___healthy": {
        "display_name": "Bell Pepper – Healthy",
        "plant": "Bell Pepper",
        "description": "The bell pepper leaf appears healthy with no visible signs of disease.",
        "prevention": [
            "Maintain crop rotation and balanced soil nutrients.",
        ],
    },

    # ── Potato ─────────────────────────────────────────────────────────────
    "Potato___Early_blight": {
        "display_name": "Potato – Early Blight",
        "plant": "Potato",
        "description": (
            "Early blight (Alternaria solani) starts as small dark spots with "
            "concentric rings (target-board pattern) on older leaves, progressing "
            "upward. Severe infections reduce tuber yield and quality."
        ),
        "prevention": [
            "Apply fungicides (chlorothalonil, mancozeb) at the first sign of disease.",
            "Ensure adequate potassium nutrition to strengthen plants.",
            "Rotate crops and destroy infected plant debris.",
            "Avoid excessive irrigation and maintain plant vigour.",
        ],
    },
    "Potato___Late_blight": {
        "display_name": "Potato – Late Blight",
        "plant": "Potato",
        "description": (
            "Late blight (Phytophthora infestans) is a devastating disease causing "
            "water-soaked lesions that rapidly turn brown-black, often with a white "
            "mould on the underside of leaves in humid conditions. It can destroy "
            "an entire crop within days."
        ),
        "prevention": [
            "Apply protective fungicides (metalaxyl, chlorothalonil) preventively.",
            "Use certified blight-free seed potatoes.",
            "Hill soil around plants to protect tubers.",
            "Destroy volunteer potatoes and cull piles.",
            "Monitor weather forecasts for blight-conducive conditions.",
        ],
    },
    "Potato___healthy": {
        "display_name": "Potato – Healthy",
        "plant": "Potato",
        "description": "The potato leaf appears healthy with no visible signs of disease.",
        "prevention": [
            "Use certified seed potatoes and practice crop rotation.",
        ],
    },

    # ── Raspberry ──────────────────────────────────────────────────────────
    "Raspberry___healthy": {
        "display_name": "Raspberry – Healthy",
        "plant": "Raspberry",
        "description": "The raspberry leaf appears healthy with no visible signs of disease.",
        "prevention": [
            "Prune floricanes after harvest and maintain good air circulation.",
        ],
    },

    # ── Soybean ────────────────────────────────────────────────────────────
    "Soybean___healthy": {
        "display_name": "Soybean – Healthy",
        "plant": "Soybean",
        "description": "The soybean leaf appears healthy with no visible signs of disease.",
        "prevention": [
            "Rotate crops and scout fields regularly during the growing season.",
        ],
    },

    # ── Squash ─────────────────────────────────────────────────────────────
    "Squash___Powdery_mildew": {
        "display_name": "Squash – Powdery Mildew",
        "plant": "Squash",
        "description": (
            "Powdery mildew on squash (Podosphaera xanthii / Erysiphe cichoracearum) "
            "appears as white powdery patches on leaf surfaces, petioles, and stems. "
            "It causes premature leaf senescence and reduced fruit production."
        ),
        "prevention": [
            "Apply sulphur, potassium bicarbonate, or neem oil sprays preventively.",
            "Plant mildew-resistant varieties.",
            "Space plants adequately for good airflow.",
            "Water at the base of plants, not from overhead.",
        ],
    },

    # ── Strawberry ─────────────────────────────────────────────────────────
    "Strawberry___Leaf_scorch": {
        "display_name": "Strawberry – Leaf Scorch",
        "plant": "Strawberry",
        "description": (
            "Leaf scorch (Diplocarpon earlianum) produces small, irregular dark "
            "purple spots that coalesce and cause leaf margins and tips to appear "
            "scorched. Severe infection reduces photosynthesis and plant vigour."
        ),
        "prevention": [
            "Apply fungicides (captan, myclobutanil) during wet spring weather.",
            "Remove and destroy old infected leaves after renovation.",
            "Avoid overhead irrigation; use drip systems.",
            "Plant certified disease-free transplants.",
        ],
    },
    "Strawberry___healthy": {
        "display_name": "Strawberry – Healthy",
        "plant": "Strawberry",
        "description": "The strawberry leaf appears healthy with no visible signs of disease.",
        "prevention": [
            "Maintain good bed hygiene and regular monitoring.",
        ],
    },

    # ── Tomato ─────────────────────────────────────────────────────────────
    "Tomato___Bacterial_spot": {
        "display_name": "Tomato – Bacterial Spot",
        "plant": "Tomato",
        "description": (
            "Bacterial spot (Xanthomonas spp.) causes small, water-soaked leaf "
            "spots that become brown with yellow halos. Infected fruit develop "
            "raised, scabby lesions that reduce marketability."
        ),
        "prevention": [
            "Use disease-free seed and transplants.",
            "Apply copper-based sprays from transplanting onwards.",
            "Rotate crops and avoid working in wet fields.",
            "Remove and destroy crop debris after harvest.",
        ],
    },
    "Tomato___Early_blight": {
        "display_name": "Tomato – Early Blight",
        "plant": "Tomato",
        "description": (
            "Early blight (Alternaria solani) produces dark, concentric-ringed "
            "spots on older leaves, causing yellowing and defoliation from the "
            "bottom of the plant upward."
        ),
        "prevention": [
            "Apply fungicides (chlorothalonil, azoxystrobin) preventively.",
            "Mulch around plants to reduce soil splash.",
            "Stake or cage plants to improve air circulation.",
            "Remove lower infected leaves promptly.",
        ],
    },
    "Tomato___Late_blight": {
        "display_name": "Tomato – Late Blight",
        "plant": "Tomato",
        "description": (
            "Late blight (Phytophthora infestans) creates large, greasy, "
            "grey-green lesions on leaves and stems that rapidly turn brown. "
            "It can destroy a crop within a week under favourable conditions."
        ),
        "prevention": [
            "Apply systemic fungicides (metalaxyl) at the first sign of disease.",
            "Destroy volunteer tomato and potato plants nearby.",
            "Avoid dense planting and overhead irrigation.",
            "Monitor weather alerts for blight risk.",
        ],
    },
    "Tomato___Leaf_Mold": {
        "display_name": "Tomato – Leaf Mold",
        "plant": "Tomato",
        "description": (
            "Tomato leaf mold (Passalora fulva) produces pale green to yellow "
            "patches on upper leaf surfaces with olive-brown velvety mould "
            "underneath. It thrives in humid greenhouse conditions."
        ),
        "prevention": [
            "Reduce humidity by improving ventilation in greenhouses.",
            "Apply fungicides (chlorothalonil, copper) preventively.",
            "Use resistant varieties with Cf resistance genes.",
            "Avoid overhead watering and water in the morning.",
        ],
    },
    "Tomato___Septoria_leaf_spot": {
        "display_name": "Tomato – Septoria Leaf Spot",
        "plant": "Tomato",
        "description": (
            "Septoria leaf spot (Septoria lycopersici) is one of the most "
            "destructive foliar diseases of tomato. It produces numerous small "
            "circular spots with dark brown margins and light grey centres, "
            "causing severe defoliation."
        ),
        "prevention": [
            "Apply fungicides containing chlorothalonil or mancozeb.",
            "Remove infected lower leaves and destroy them.",
            "Avoid overhead irrigation and splashing soil onto leaves.",
            "Rotate tomatoes with non-solanaceous crops for 2–3 years.",
        ],
    },
    "Tomato___Spider_mites Two-spotted_spider_mite": {
        "display_name": "Tomato – Spider Mites",
        "plant": "Tomato",
        "description": (
            "Two-spotted spider mites (Tetranychus urticae) cause stippling, "
            "bronzing, and fine webbing on leaves. Severe infestations lead to "
            "leaf drop and significantly reduced yields, especially in hot, dry weather."
        ),
        "prevention": [
            "Apply miticides (abamectin, bifenazate) when mites are first detected.",
            "Use predatory mites (Phytoseiulus persimilis) for biological control.",
            "Keep plants well-watered — stressed plants are more susceptible.",
            "Remove heavily infested leaves and plant debris.",
        ],
    },
    "Tomato___Target_Spot": {
        "display_name": "Tomato – Target Spot",
        "plant": "Tomato",
        "description": (
            "Target spot (Corynespora cassiicola) causes concentric-ringed brown "
            "lesions on leaves, stems, and fruit. It can be confused with early "
            "blight but tends to affect all parts of the plant."
        ),
        "prevention": [
            "Apply fungicides (chlorothalonil, fluxapyroxad) at first sign.",
            "Improve plant spacing and staking for better airflow.",
            "Remove heavily infected leaves.",
        ],
    },
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": {
        "display_name": "Tomato – Yellow Leaf Curl Virus",
        "plant": "Tomato",
        "description": (
            "Tomato yellow leaf curl virus (TYLCV) is transmitted by the silverleaf "
            "whitefly. Infected plants show upward leaf curling, yellowing, stunting, "
            "and drastically reduced fruit set. There is no cure once infected."
        ),
        "prevention": [
            "Control whitefly populations with insecticides or reflective mulches.",
            "Use TYLCV-resistant tomato varieties.",
            "Remove and destroy infected plants immediately.",
            "Use insect-proof netting in nurseries.",
        ],
    },
    "Tomato___Tomato_mosaic_virus": {
        "display_name": "Tomato – Mosaic Virus",
        "plant": "Tomato",
        "description": (
            "Tomato mosaic virus (ToMV) causes mottled light and dark green "
            "patterns on leaves, leaf distortion, and stunted growth. It is "
            "highly persistent in soil and on tools."
        ),
        "prevention": [
            "Use ToMV-resistant varieties.",
            "Disinfect tools and hands with soap or bleach solutions.",
            "Remove and destroy infected plants.",
            "Control aphid vectors with insecticides.",
        ],
    },
    "Tomato___healthy": {
        "display_name": "Tomato – Healthy",
        "plant": "Tomato",
        "description": "The tomato leaf appears healthy with no visible signs of disease.",
        "prevention": [
            "Continue good cultural practices: crop rotation, balanced nutrition, and regular scouting.",
        ],
    },
}


def get_disease_info(class_name: str) -> dict:
    """
    Return disease info dict for the given class name.
    Falls back to a generic response if the class is not in the dictionary.
    """
    if class_name in DISEASE_INFO:
        return DISEASE_INFO[class_name]

    # Generic fallback
    parts = class_name.replace("_", " ").split("___") if "___" in class_name else [class_name, "Unknown"]
    plant = parts[0].strip()
    disease = parts[1].strip() if len(parts) > 1 else "Unknown Condition"
    is_healthy = "healthy" in class_name.lower()

    return {
        "display_name": f"{plant} – {disease}",
        "plant": plant,
        "description": (
            f"The {plant.lower()} leaf appears healthy with no visible disease signs."
            if is_healthy
            else f"A disease condition ({disease}) has been detected on the {plant.lower()} leaf."
        ),
        "prevention": [
            "Consult a local agricultural extension officer for specific advice.",
            "Practice crop rotation and maintain balanced soil nutrition.",
        ],
    }
