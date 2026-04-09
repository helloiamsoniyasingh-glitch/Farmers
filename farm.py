import streamlit as st
from datetime import datetime

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Indian Smart Farmer Pro", layout="wide")

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

.main-title {
    font-size: 40px;
    font-weight: 700;
    color: #2e7d32;
    text-align: center;
}

.sub-title {
    text-align: center;
    color: gray;
    margin-bottom: 30px;
}

.card {
    background: white;
    padding: 15px;
    border-radius: 15px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
    transition: 0.3s;
    text-align: center;
}

.card:hover {
    transform: scale(1.05);
}

.badge {
    background-color: #2e7d32;
    color: white;
    padding: 5px 10px;
    border-radius: 10px;
    font-size: 12px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown('<div class="main-title">🌱 Indian Smart Farmer Pro</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Crop Recommendation System for Smart Farming</div>', unsafe_allow_html=True)

# ---------------- CROP DATABASE ----------------
crop_db = {
    "Rice": {"category": "Cereal", "duration": "120-150 days", "temp": "20-30°C", "water": "High", "spacing": "20x15 cm", "soil": ["Alluvial", "Clay"]},
    "Wheat": {"category": "Cereal", "duration": "110-130 days", "temp": "15-25°C", "water": "Medium", "spacing": "22x10 cm", "soil": ["Alluvial", "Black"]},
    "Maize": {"category": "Cereal", "duration": "90-110 days", "temp": "18-27°C", "water": "Medium", "spacing": "60x20 cm", "soil": ["Alluvial", "Red"]},
    "Tomato": {"category": "Vegetable", "duration": "70-90 days", "temp": "20-25°C", "water": "Medium", "spacing": "60x45 cm", "soil": ["Alluvial", "Sandy"]},
    "Potato": {"category": "Vegetable", "duration": "80-100 days", "temp": "15-20°C", "water": "Medium", "spacing": "45x20 cm", "soil": ["Sandy", "Alluvial"]},
    "Onion": {"category": "Vegetable", "duration": "90-120 days", "temp": "13-24°C", "water": "Low", "spacing": "10x10 cm", "soil": ["Alluvial", "Black"]},
    "Banana": {"category": "Fruit", "duration": "300-360 days", "temp": "25-35°C", "water": "High", "spacing": "2x2 m", "soil": ["Alluvial"]},
    "Mango": {"category": "Fruit", "duration": "3-5 years", "temp": "24-30°C", "water": "Medium", "spacing": "10x10 m", "soil": ["Alluvial", "Red"]},
    "Sugarcane": {"category": "Cash Crop", "duration": "10-12 months", "temp": "20-35°C", "water": "High", "spacing": "75x30 cm", "soil": ["Alluvial", "Black"]},
    "Cotton": {"category": "Cash Crop", "duration": "150-180 days", "temp": "21-30°C", "water": "Medium", "spacing": "75x30 cm", "soil": ["Black"]},
    "Brinjal": {"category": "Vegetable", "duration": "100-120 days", "temp": "25-30°C", "water": "Medium", "spacing": "60x60 cm", "soil": ["Alluvial", "Red"]},
    "Chilli": {"category": "Vegetable", "duration": "90-120 days", "temp": "20-30°C", "water": "Low", "spacing": "45x45 cm", "soil": ["Red", "Sandy"]},
    "Marigold": {"category": "Flower", "duration": "60-80 days", "temp": "18-25°C", "water": "Low", "spacing": "30x30 cm", "soil": ["Alluvial"]},
    "Rose": {"category": "Flower", "duration": "Perennial", "temp": "15-28°C", "water": "Medium", "spacing": "60x60 cm", "soil": ["Alluvial"]},
    "Jasmine": {"category": "Flower", "duration": "Perennial", "temp": "20-35°C", "water": "Medium", "spacing": "1x1 m", "soil": ["Red"]},
    "Tuberose": {"category": "Flower", "duration": "90-120 days", "temp": "20-30°C", "water": "Medium", "spacing": "30x30 cm", "soil": ["Sandy"]},
    "Cauliflower": {"category": "Vegetable", "duration": "80-100 days", "temp": "15-20°C", "water": "Medium", "spacing": "45x45 cm", "soil": ["Alluvial"]},
    "Okra": {"category": "Vegetable", "duration": "50-65 days", "temp": "25-35°C", "water": "Low", "spacing": "45x30 cm", "soil": ["Alluvial", "Red"]}
}

# ---------------- IMAGE DATABASE ----------------
crop_images = {
    "Rice": "https://images.unsplash.com/photo-1598514982526-0d9c4d9f4c1d",
    "Wheat": "https://images.unsplash.com/photo-1606787366850-de6330128bfc",
    "Maize": "https://images.unsplash.com/photo-1606788075761-7e1a6f3cbb2a",
    "Tomato": "https://images.unsplash.com/photo-1567306226416-28f0efdc88ce",
    "Potato": "https://images.unsplash.com/photo-1582515073490-dc5c0c2c2a0d",
    "Onion": "https://images.unsplash.com/photo-1587049352851-8d4e89133924",
    "Banana": "https://images.unsplash.com/photo-1574226516831-e1dff420e12b",
    "Mango": "https://images.unsplash.com/photo-1550258987-190a2d41a8ba",
    "Sugarcane": "https://images.unsplash.com/photo-1598515213695-5f1d44b2f3f2",
    "Cotton": "https://images.unsplash.com/photo-1606760227091-3dd870d97f1d",
    "Brinjal": "https://images.unsplash.com/photo-1592928304827-49d6f2a3c6f9",
    "Chilli": "https://images.unsplash.com/photo-1589307004395-1c0c6f8d9d4b",
    "Marigold": "https://images.unsplash.com/photo-1501004318641-b39e6451bec6",
    "Rose": "https://images.unsplash.com/photo-1496065187959-7f07b8353c55",
    "Jasmine": "https://images.unsplash.com/photo-1589394815804-964ed0be2eb5",
    "Tuberose": "https://images.unsplash.com/photo-1524594154908-edd0acb5b3d9",
    "Cauliflower": "https://images.unsplash.com/photo-1615485290382-441e4d049cb5",
    "Okra": "https://images.unsplash.com/photo-1592928304971-32c6f6b6b9b6"
}

# ---------------- INPUT SECTION ----------------
col1, col2, col3 = st.columns(3)

with col1:
    nitrogen = st.number_input("Nitrogen", 0, 150)
    phosphorus = st.number_input("Phosphorus", 0, 150)
    potassium = st.number_input("Potassium", 0, 150)

with col2:
    soil_type = st.selectbox("Soil Type", ["Alluvial", "Black", "Red", "Laterite", "Sandy", "Clay"])
    rainfall = st.number_input("Rainfall (mm)", 0, 3000)

with col3:
    soil_depth = st.selectbox("Soil Depth", ["Shallow", "Medium", "Deep"])
    ph = st.slider("Soil pH", 0.0, 14.0, 7.0)

# ---------------- RECOMMENDATION FUNCTION ----------------
def recommend_crops(soil, rain):
    results = []
    for crop, details in crop_db.items():
        if soil in details["soil"] and rain >= 400:
            results.append(crop)
    return results

# ---------------- BUTTON ----------------
if st.button("Analyze & Generate Report"):
    crops = recommend_crops(soil_type, rainfall)

    st.subheader("🌾 Recommended Crops")

    cols = st.columns(3)
    for i, crop in enumerate(crops):
        with cols[i % 3]:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.image(crop_images[crop])
            st.markdown(f'<div class="badge">{crop_db[crop]["category"]}</div>', unsafe_allow_html=True)
            st.subheader(crop)

            with st.expander("View Details"):
                st.write(f"Duration: {crop_db[crop]['duration']}")
                st.write(f"Temperature: {crop_db[crop]['temp']}")
                st.write(f"Water: {crop_db[crop]['water']}")
                st.write(f"Spacing: {crop_db[crop]['spacing']}")

            st.markdown('</div>', unsafe_allow_html=True)

    # ---------------- REPORT ----------------
    st.subheader("📄 Farm Report")

    st.write(f"Date: {datetime.now().strftime('%Y-%m-%d')}")
    st.write(f"Soil Type: {soil_type}")
    st.write(f"Rainfall: {rainfall} mm")
    st.write(f"Nitrogen: {nitrogen}")
    st.write(f"Phosphorus: {phosphorus}")
    st.write(f"Potassium: {potassium}")
    st.write(f"Soil pH: {ph}")
    st.write(f"Recommended Crops: {len(crops)}")