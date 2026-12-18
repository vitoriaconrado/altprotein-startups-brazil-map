import folium
import streamlit as st
from folium.plugins import MarkerCluster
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
    "Cultivated meat/Cellular Agriculture": "#ad756b",
    "Fermentation": "#718697",
    "Plant-based": "#74866b",
}
categories = list(category_colors)

info_column, map_column = st.columns([1, 2.4], gap="large")

with info_column:
    st.subheader("Explore the map")
    selected_categories = st.multiselect(
        "Filter by category", categories, default=categories
    )
    visible_startups = [
        startup for startup in startups if startup["category"] in selected_categories
    ]
    st.caption(f"Showing {len(visible_startups)} of {len(startups)} startups")

    if visible_startups:
        startup_names = [startup["name"] for startup in visible_startups]
        selected_name = st.selectbox("Startup details", startup_names)
        selected_startup = next(
            startup for startup in visible_startups if startup["name"] == selected_name
        )
        st.markdown(f"### {selected_startup['name']}")
        st.markdown(f"**Category**  \n{selected_startup['category']}")
        st.markdown(f"**Location**  \n{selected_startup['city']}, Brazil")
        st.caption("Select a startup above to view its details. Click a map marker for the same information.")
    else:
        st.info("Select at least one category to see startups.")

map_view = folium.Map(
    location=[-14.2350, -51.9253],
    zoom_start=4,
    tiles="CartoDB positron",
    control_scale=True,
)

folium.Element(
    """
    <style>
      .marker-cluster-small, .marker-cluster-medium, .marker-cluster-large {
        background-color: rgba(113, 134, 119, 0.28);
      }
      .marker-cluster-small div, .marker-cluster-medium div,
      .marker-cluster-large div {
        background-color: #718677;
        color: #fff;
      }
    </style>
    """
).add_to(map_view.get_root().header)

marker_cluster = MarkerCluster(
    name="Startups", show_coverage_on_hover=False, spiderfy_on_max_zoom=True
).add_to(map_view)

for startup in visible_startups:
    marker_color = category_colors[startup["category"]]
    folium.Marker(
        location=[startup["lat"], startup["lon"]],
        tooltip=startup["name"],
        popup=(
            f"<b>{startup['name']}</b><br>"
            f"{startup['category']}<br>{startup['city']}, Brazil"
        ),
        icon=folium.DivIcon(
            icon_size=(18, 18),
            icon_anchor=(9, 9),
            html=(
                f'<div style="width: 14px; height: 14px; '
                f'background: {marker_color}; border: 2px solid #fff; '
                f'border-radius: 50%; box-shadow: 0 1px 4px rgba(0,0,0,.4);"></div>'
            ),
        ),
    ).add_to(marker_cluster)

with map_column:
    st_folium(map_view, height=650, use_container_width=True)
