import os
from dotenv import load_dotenv
load_dotenv()
# Advice database per disease
DISEASE_ADVICE = {
    "Apple - Apple Scab": {
        "what": "🔍 Apple Scab is a fungal disease caused by Venturia inaequalis. It creates dark, scaly lesions on leaves and fruits.",
        "treatment": "🌱 Treatment Steps:\n1. Remove and destroy all infected leaves immediately\n2. Apply fungicide spray (captan or myclobutanil) every 7-10 days\n3. Prune branches to improve air circulation\n4. Rake and dispose of fallen leaves in autumn",
        "prevention": "🛡️ Prevention:\n• Plant scab-resistant apple varieties\n• Avoid overhead watering\n• Apply dormant spray before buds open in spring",
        "warning": "🚨 Watch For:\n• Lesions spreading to fruits\n• Premature leaf drop weakening the tree"
    },
    "Apple - Black Rot": {
        "what": "🔍 Black Rot is a fungal disease causing circular brown spots with purple borders on leaves and rotting fruits.",
        "treatment": "🌱 Treatment Steps:\n1. Prune out all dead or diseased branches\n2. Remove mummified fruits from tree and ground\n3. Apply copper-based fungicide every 10 days\n4. Disinfect pruning tools with bleach solution",
        "prevention": "🛡️ Prevention:\n• Keep the area under trees clean\n• Avoid wounding the bark\n• Ensure good drainage around roots",
        "warning": "🚨 Watch For:\n• Black rotting areas spreading on fruits\n• Cankers forming on branches"
    },
    "Apple - Cedar Apple Rust": {
        "what": "🔍 Cedar Apple Rust is a fungal disease causing bright orange-yellow spots on apple leaves and fruits.",
        "treatment": "🌱 Treatment Steps:\n1. Apply fungicide (myclobutanil) at bud break\n2. Remove nearby cedar or juniper trees if possible\n3. Spray every 7-10 days during wet spring weather\n4. Remove infected leaves promptly",
        "prevention": "🛡️ Prevention:\n• Plant rust-resistant apple varieties\n• Avoid planting near cedar or juniper trees\n• Apply preventive fungicide in early spring",
        "warning": "🚨 Watch For:\n• Orange tube-like structures on leaves\n• Premature defoliation weakening the tree"
    },
    "Cherry - Powdery Mildew": {
        "what": "🔍 Powdery Mildew appears as white powdery coating on cherry leaves and shoots. It thrives in warm dry weather.",
        "treatment": "🌱 Treatment Steps:\n1. Remove and dispose of infected leaves\n2. Apply sulfur-based or potassium bicarbonate fungicide\n3. Avoid excess nitrogen fertilizer\n4. Prune to improve air circulation",
        "prevention": "🛡️ Prevention:\n• Plant in full sun with good airflow\n• Avoid overhead watering\n• Choose mildew-resistant cherry varieties",
        "warning": "🚨 Watch For:\n• Leaves curling and turning yellow\n• Stunted new growth on shoots"
    },
    "Corn - Gray Leaf Spot": {
        "what": "🔍 Gray Leaf Spot is a fungal disease causing rectangular gray-brown lesions that run parallel to leaf veins on corn.",
        "treatment": "🌱 Treatment Steps:\n1. Apply fungicide (strobilurin-based) at early sign\n2. Ensure proper plant spacing for airflow\n3. Remove and destroy infected crop residue\n4. Scout fields regularly in humid weather",
        "prevention": "🛡️ Prevention:\n• Plant resistant corn hybrids\n• Rotate crops — avoid planting corn after corn\n• Till soil to bury infected residue",
        "warning": "🚨 Watch For:\n• Lesions merging to kill entire leaves\n• Rapid spread during warm humid nights"
    },
    "Corn - Common Rust": {
        "what": "🔍 Common Rust causes small powdery brick-red pustules on both sides of corn leaves. It spreads through wind-blown spores.",
        "treatment": "🌱 Treatment Steps:\n1. Apply fungicide (azoxystrobin) at first sign of pustules\n2. Scout fields regularly especially in humid weather\n3. Remove heavily infected leaves if manageable\n4. Ensure adequate plant spacing",
        "prevention": "🛡️ Prevention:\n• Plant rust-resistant corn hybrids\n• Avoid planting in low-lying humid areas\n• Monitor weather — rust thrives in cool humid conditions",
        "warning": "🚨 Watch For:\n• Pustules turning dark brown as spores mature\n• Rapid spread across entire field in humid weather"
    },
    "Corn - Northern Leaf Blight": {
        "what": "🔍 Northern Leaf Blight causes long cigar-shaped gray-green lesions on corn leaves. Severe infections can cause major yield loss.",
        "treatment": "🌱 Treatment Steps:\n1. Apply fungicide (propiconazole) at early tassel stage\n2. Remove infected leaves where feasible\n3. Avoid overhead irrigation\n4. Destroy crop residue after harvest",
        "prevention": "🛡️ Prevention:\n• Use resistant hybrid varieties\n• Rotate crops yearly\n• Avoid dense planting",
        "warning": "🚨 Watch For:\n• Lesions spreading to ear husks\n• Entire plant dying back prematurely"
    },
    "Grape - Black Rot": {
        "what": "🔍 Black Rot is a fungal disease causing brown leaf spots and shriveled black mummified berries on grapevines.",
        "treatment": "🌱 Treatment Steps:\n1. Remove and destroy all mummified berries\n2. Apply fungicide (myclobutanil) before bloom\n3. Prune vines for better air circulation\n4. Keep ground under vines clean",
        "prevention": "🛡️ Prevention:\n• Train vines to improve airflow\n• Apply protective fungicide early in season\n• Remove all debris at end of season",
        "warning": "🚨 Watch For:\n• Berries shriveling and turning black\n• Disease spreading to entire cluster"
    },
    "Grape - Esca (Black Measles)": {
        "what": "🔍 Esca is a complex fungal disease causing tiger-stripe patterns on leaves and dark spots on berries. It can kill vines over time.",
        "treatment": "🌱 Treatment Steps:\n1. Prune out infected wood cutting 10cm below symptoms\n2. Seal pruning wounds with wound paste\n3. Remove and burn severely infected vines\n4. Avoid pruning in wet weather",
        "prevention": "🛡️ Prevention:\n• Always seal large pruning cuts\n• Prune during dry weather only\n• Use clean sterilized pruning tools",
        "warning": "🚨 Watch For:\n• Sudden vine collapse in summer (apoplexy)\n• Wood showing dark streaking when cut"
    },
    "Grape - Leaf Blight": {
        "what": "🔍 Grape Leaf Blight causes irregular dark brown spots on leaves that eventually dry out and fall off, weakening the vine.",
        "treatment": "🌱 Treatment Steps:\n1. Remove and destroy infected leaves\n2. Apply copper-based fungicide\n3. Improve airflow through canopy management\n4. Avoid wetting foliage when irrigating",
        "prevention": "🛡️ Prevention:\n• Maintain open vine canopy\n• Apply preventive fungicide before wet season\n• Keep vineyard floor clean",
        "warning": "🚨 Watch For:\n• Premature defoliation reducing fruit quality\n• Symptoms spreading to fruit clusters"
    },
    "Orange - Citrus Greening": {
        "what": "🔍 Citrus Greening (HLB) is a devastating bacterial disease spread by insects. It causes yellowing leaves and misshapen bitter fruits. There is no cure.",
        "treatment": "🌱 Management Steps:\n1. Remove and destroy infected trees immediately\n2. Control the Asian citrus psyllid insect with insecticide\n3. Do not move plant material from infected areas\n4. Notify local agricultural authorities",
        "prevention": "🛡️ Prevention:\n• Use certified disease-free nursery trees\n• Monitor and control psyllid populations\n• Inspect trees regularly for early symptoms",
        "warning": "🚨 Watch For:\n• Asymmetric yellowing of leaves (blotchy mottle)\n• Small lopsided green fruits that never ripen"
    },
    "Peach - Bacterial Spot": {
        "what": "🔍 Bacterial Spot causes water-soaked spots on peach leaves and fruits that turn dark and crack. It thrives in warm wet weather.",
        "treatment": "🌱 Treatment Steps:\n1. Apply copper-based bactericide in early spring\n2. Remove and destroy infected twigs and leaves\n3. Avoid overhead irrigation\n4. Prune for better air circulation",
        "prevention": "🛡️ Prevention:\n• Plant resistant peach varieties\n• Avoid working in orchard when wet\n• Apply preventive copper spray before rain",
        "warning": "🚨 Watch For:\n• Fruits cracking and becoming unmarketable\n• Severe defoliation weakening the tree"
    },
    "Pepper - Bacterial Spot": {
        "what": "🔍 Bacterial Spot on pepper causes water-soaked dark spots on leaves and raised scab-like spots on fruits.",
        "treatment": "🌱 Treatment Steps:\n1. Apply copper-based bactericide immediately\n2. Remove infected plant parts\n3. Avoid working with plants when wet\n4. Water at base — never on leaves",
        "prevention": "🛡️ Prevention:\n• Use certified disease-free seeds\n• Rotate crops every 2-3 years\n• Avoid overhead irrigation",
        "warning": "🚨 Watch For:\n• Lesions spreading rapidly in wet weather\n• Fruits developing deep cracked scabs"
    },
    "Potato - Early Blight": {
        "what": "🔍 Early Blight on potato causes dark brown spots with concentric rings on older leaves. It weakens the plant over time.",
        "treatment": "🌱 Treatment Steps:\n1. Remove infected lower leaves immediately\n2. Apply fungicide (chlorothalonil) every 7-10 days\n3. Avoid overhead watering\n4. Hill soil around plants to protect tubers",
        "prevention": "🛡️ Prevention:\n• Use certified disease-free seed potatoes\n• Rotate crops every 3 years\n• Maintain proper plant nutrition",
        "warning": "🚨 Watch For:\n• Lesions spreading upward to newer growth\n• Tubers showing dark sunken spots"
    },
    "Potato - Late Blight": {
        "what": "🔍 Late Blight on potato is extremely destructive caused by Phytophthora infestans. Dark water-soaked lesions spread rapidly in cool wet weather.",
        "treatment": "🌱 Treatment Steps:\n1. Apply copper-based fungicide immediately\n2. Remove and destroy all infected plants\n3. Do not leave infected tubers in the ground\n4. Harvest remaining healthy tubers quickly",
        "prevention": "🛡️ Prevention:\n• Plant certified blight-resistant varieties\n• Avoid overhead irrigation\n• Monitor forecasts — blight spreads in wet cool weather",
        "warning": "🚨 Watch For:\n• White fuzzy mold under leaves in humid mornings\n• Rapid collapse of entire crop — act within 24 hours!"
    },
    "Squash - Powdery Mildew": {
        "what": "🔍 Powdery Mildew on squash causes white powdery patches on leaves. It reduces plant vigor and fruit quality.",
        "treatment": "🌱 Treatment Steps:\n1. Remove heavily infected leaves\n2. Apply potassium bicarbonate or neem oil spray\n3. Improve air circulation by spacing plants\n4. Avoid excess nitrogen fertilizer",
        "prevention": "🛡️ Prevention:\n• Plant resistant squash varieties\n• Water at base in morning\n• Avoid overcrowding plants",
        "warning": "🚨 Watch For:\n• Entire leaf surface turning white\n• Premature leaf death reducing fruit size"
    },
    "Strawberry - Leaf Scorch": {
        "what": "🔍 Leaf Scorch causes small dark purple spots on strawberry leaves that enlarge and cause leaf edges to look scorched or burned.",
        "treatment": "🌱 Treatment Steps:\n1. Remove and destroy infected leaves\n2. Apply fungicide (captan or copper) every 10 days\n3. Avoid wetting foliage when watering\n4. Renovate beds after harvest by mowing and thinning",
        "prevention": "🛡️ Prevention:\n• Plant certified disease-free runners\n• Ensure good drainage in beds\n• Avoid overcrowding plants",
        "warning": "🚨 Watch For:\n• Entire leaves turning brown and dying\n• Reduced fruit yield next season"
    },
    "Tomato - Bacterial Spot": {
        "what": "🔍 Bacterial Spot on tomato causes small water-soaked spots on leaves and raised scab-like spots on fruits. It spreads in warm wet conditions.",
        "treatment": "🌱 Treatment Steps:\n1. Apply copper-based bactericide immediately\n2. Remove and dispose of infected leaves\n3. Avoid overhead watering\n4. Stake plants to improve air circulation",
        "prevention": "🛡️ Prevention:\n• Use certified disease-free seeds\n• Rotate crops every 2-3 years\n• Disinfect tools regularly",
        "warning": "🚨 Watch For:\n• Spots turning brown and falling out leaving holes\n• Fruits developing raised corky spots"
    },
    "Tomato - Early Blight": {
        "what": "🔍 Early Blight is a common fungal disease caused by Alternaria solani. It creates dark brown spots with yellow rings on lower leaves first.",
        "treatment": "🌱 Treatment Steps:\n1. Remove infected leaves from bottom of plant\n2. Apply fungicide (chlorothalonil) every 7 days\n3. Water at base — never on leaves\n4. Add mulch around base to prevent soil splash",
        "prevention": "🛡️ Prevention:\n• Rotate tomato crops every 2-3 years\n• Space plants well for air circulation\n• Avoid working with plants when wet",
        "warning": "🚨 Watch For:\n• Spots spreading upward to newer leaves\n• Stems showing dark lesions near soil"
    },
    "Tomato - Late Blight": {
        "what": "🔍 Late Blight is a devastating disease caused by Phytophthora infestans. It spreads extremely fast in cool wet weather.",
        "treatment": "🌱 Treatment Steps:\n1. Apply copper-based fungicide immediately\n2. Remove and bag all infected plant parts\n3. Do not compost — throw infected material away\n4. Spray remaining healthy plants as prevention",
        "prevention": "🛡️ Prevention:\n• Plant resistant tomato varieties\n• Avoid overhead irrigation\n• Ensure good air flow between plants",
        "warning": "🚨 Watch For:\n• White fuzzy growth under leaves\n• Entire plant collapsing within days — act fast!"
    },
    "Tomato - Leaf Mold": {
        "what": "🔍 Leaf Mold causes yellow patches on upper leaf surface and olive-green mold underneath. Common in humid conditions.",
        "treatment": "🌱 Treatment Steps:\n1. Remove all infected leaves carefully\n2. Improve ventilation around plants\n3. Apply fungicide (mancozeb or copper spray)\n4. Reduce humidity by spacing plants apart",
        "prevention": "🛡️ Prevention:\n• Keep humidity below 85%\n• Water in morning so leaves dry during day\n• Use resistant tomato varieties",
        "warning": "🚨 Watch For:\n• Mold spreading to stems and fruits\n• Rapid yellowing of entire plant"
    },
    "Tomato - Septoria Leaf Spot": {
        "what": "🔍 Septoria Leaf Spot causes small circular spots with dark borders and light centers on tomato leaves. It starts on lower leaves.",
        "treatment": "🌱 Treatment Steps:\n1. Remove infected leaves immediately\n2. Apply fungicide (chlorothalonil or copper) every 7-10 days\n3. Mulch around base to prevent soil splash\n4. Avoid overhead watering",
        "prevention": "🛡️ Prevention:\n• Rotate crops every 2-3 years\n• Remove all plant debris at season end\n• Space plants for good airflow",
        "warning": "🚨 Watch For:\n• Rapid defoliation from bottom up\n• Entire plant losing leaves before fruits ripen"
    },
    "Tomato - Spider Mites": {
        "what": "🔍 Spider Mites are tiny pests that cause stippled yellow dots on tomato leaves and fine webbing underneath. They thrive in hot dry weather.",
        "treatment": "🌱 Treatment Steps:\n1. Spray plants with strong stream of water to dislodge mites\n2. Apply neem oil or insecticidal soap spray\n3. Introduce natural predators like ladybugs\n4. Repeat treatment every 5-7 days",
        "prevention": "🛡️ Prevention:\n• Keep plants well watered — mites love stressed dry plants\n• Avoid dusty conditions around plants\n• Monitor undersides of leaves regularly",
        "warning": "🚨 Watch For:\n• Leaves turning bronze and dropping\n• Heavy webbing covering entire plant"
    },
    "Tomato - Target Spot": {
        "what": "🔍 Target Spot causes circular brown lesions with concentric rings (like a target) on tomato leaves fruits and stems.",
        "treatment": "🌱 Treatment Steps:\n1. Remove infected leaves and fruits\n2. Apply fungicide (azoxystrobin) every 7-14 days\n3. Improve air circulation by pruning\n4. Avoid wetting foliage",
        "prevention": "🛡️ Prevention:\n• Space plants adequately\n• Remove plant debris at season end\n• Rotate crops annually",
        "warning": "🚨 Watch For:\n• Lesions appearing on green fruits\n• Rapid defoliation in warm wet weather"
    },
    "Tomato - Yellow Leaf Curl Virus": {
        "what": "🔍 Tomato Yellow Leaf Curl Virus is spread by whiteflies. It causes leaves to curl upward and turn yellow with stunted plant growth.",
        "treatment": "🌱 Treatment Steps:\n1. Remove and destroy infected plants immediately\n2. Control whiteflies with yellow sticky traps\n3. Apply insecticide (imidacloprid) to control whitefly vectors\n4. Cover young plants with insect-proof netting",
        "prevention": "🛡️ Prevention:\n• Plant virus-resistant tomato varieties\n• Use reflective mulch to repel whiteflies\n• Inspect plants regularly for whitefly infestations",
        "warning": "🚨 Watch For:\n• Severe stunting with no fruit production\n• Large whitefly populations on undersides of leaves"
    },
    "Tomato - Mosaic Virus": {
        "what": "🔍 Tomato Mosaic Virus causes mottled light and dark green patterns on leaves with distorted growth. It spreads through contact and tools.",
        "treatment": "🌱 Treatment Steps:\n1. Remove and destroy all infected plants\n2. Disinfect all tools with bleach solution (10%)\n3. Wash hands thoroughly before handling plants\n4. Control aphids which spread the virus",
        "prevention": "🛡️ Prevention:\n• Use certified virus-free seeds\n• Never smoke near plants — tobacco carries mosaic virus\n• Disinfect tools between plants",
        "warning": "🚨 Watch For:\n• Leaves becoming severely distorted\n• Fruits showing yellow streaks or abnormal coloring"
    },
    "default": {
        "what": "🔍 Your plant has been diagnosed with a condition that needs attention.",
        "treatment": "🌱 General Treatment Steps:\n1. Remove and dispose of all visibly infected leaves\n2. Avoid overhead watering — water at the base only\n3. Apply a suitable fungicide or pesticide spray\n4. Ensure good air circulation around the plant",
        "prevention": "🛡️ Prevention Tips:\n• Keep leaves dry and avoid overcrowding\n• Rotate crops each season\n• Use disease-resistant plant varieties",
        "warning": "🚨 Watch For:\n• Rapid spreading of spots or discoloration\n• Wilting even after proper watering"
    }
}
def get_treatment_advice(disease: str, severity: str, is_healthy: bool) -> str:
    if is_healthy:
        return (
            "✅ Your plant looks healthy! Keep up the great care.\n\n"
            "💧 Tips to keep it healthy:\n"
            "• Water regularly but avoid overwatering\n"
            "• Ensure it gets adequate sunlight daily\n"
            "• Check leaves every week for early signs of disease\n"
            "• Feed with balanced fertilizer once a month"
        )
    # Get specific advice or fallback to default
    advice_data = DISEASE_ADVICE.get(disease, DISEASE_ADVICE["default"])
    return (
        f"{advice_data['what']}\n\n"
        f"Severity: {severity}\n\n"
        f"{advice_data['treatment']}\n\n"
        f"{advice_data['prevention']}\n\n"
        f"{advice_data['warning']}"
    )