import folium
import streamlit as st
from streamlit_folium import st_folium


st.set_page_config(page_title="Alt Protein Startups Brazil Map", layout="wide")
st.title("Alt Protein Startups Brazil Map")
st.write(
    "Explore Brazilian startups working in cultivated meat, fermentation, "
    "and plant-based food innovation."
)

startups = [
    {"name": "Cellva", "category": "Cultivated meat/Cellular Agriculture", "lat": -30.0346, "lon": -51.2177, "city": "Porto Alegre"},
    {"name": "Núcleo Vitro", "category": "Cultivated meat/Cellular Agriculture", "lat": -30.0346, "lon": -51.2177, "city": "Porto Alegre"},
    {"name": "BiomeHub", "category": "Cultivated meat/Cellular Agriculture", "lat": -27.5954, "lon": -48.5480, "city": "Florianópolis"},
    {"name": "AlgaSul", "category": "Cultivated meat/Cellular Agriculture", "lat": -32.0350, "lon": -52.0986, "city": "Rio Grande"},
    {"name": "JBS Biotech Innovation Center", "category": "Cultivated meat/Cellular Agriculture", "lat": -27.5954, "lon": -48.5480, "city": "Florianópolis"},
    {"name": "Typcal", "category": "Fermentation", "lat": -23.5505, "lon": -46.6333, "city": "São Paulo"},
    {"name": "Future Cow", "category": "Fermentation", "lat": -21.1775, "lon": -47.8103, "city": "Ribeirão Preto"},
    {"name": "Fazenda Futuro", "category": "Plant-based", "lat": -22.5202, "lon": -44.0996, "city": "Volta Redonda"},
    {"name": "Superbom", "category": "Plant-based", "lat": -23.5505, "lon": -46.6333, "city": "São Paulo"},
    {"name": "NoMoo", "category": "Plant-based", "lat": -22.9068, "lon": -43.1729, "city": "Rio de Janeiro"},
    {"name": "Nude", "category": "Plant-based", "lat": -23.5505, "lon": -46.6333, "city": "São Paulo"},
    {"name": "The New (The New Butchers)", "category": "Plant-based", "lat": -23.5505, "lon": -46.6333, "city": "São Paulo"},
    {"name": "Beleaf", "category": "Plant-based", "lat": -23.5505, "lon": -46.6333, "city": "São Paulo"},
    {"name": "Vida Veg", "category": "Plant-based", "lat": -21.2450, "lon": -44.9990, "city": "Lavras"},
]

category_colors = {
    "Cultivated meat/Cellular Agriculture": "red",
    "Fermentation": "blue",
    "Plant-based": "green",
}
categories = list(category_colors)
selected_categories = st.multiselect(
    "Filter by category", categories, default=categories
)
visible_startups = [
    startup for startup in startups if startup["category"] in selected_categories
]
st.caption(f"Showing {len(visible_startups)} of {len(startups)} startups")

map_view = folium.Map(
    location=[-14.2350, -51.9253],
    zoom_start=4,
    tiles="OpenStreetMap",
    control_scale=True,
)
for startup in visible_startups:
    folium.Marker(
    location=[startup["lat"], startup["lon"]],
    tooltip=startup["name"],
    popup=f"{startup['name']} — {startup['city']}<br>{startup['category']}",
    icon=folium.DivIcon(
        icon_size=(24, 32),
        icon_anchor=(12, 32),
        html=(
            f'<i class="fa fa-map-marker" '
            f'style="color: {category_colors[startup["category"]]}; '
            f'font-size: 32px; line-height: 32px; '
            f'text-shadow: 0 1px 2px rgba(0,0,0,0.4);"></i>'
        ),
    ),
).add_to(map_view)

st_folium(map_view, height=650, use_container_width=True)
