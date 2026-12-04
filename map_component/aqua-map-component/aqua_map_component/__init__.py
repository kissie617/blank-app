
import streamlit as st

out = st.components.v2.component(
    "aqua-map-component.aqua_map_component",
    js="index-*.js",
    html='<div class="react-root"></div>',
)

def aqua_map_component(name, selected_country=None, key=None):

    component_value = out(
        name=name,
        key=key,
        default={},
        data={
            "name": name,
            "selected_country": selected_country
        },
        on_country_clicked_change=lambda: None,
    )

    return component_value
