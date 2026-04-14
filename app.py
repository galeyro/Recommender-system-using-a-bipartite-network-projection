import streamlit as st
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

# Configuracion de pagina de Streamlit
st.set_page_config(page_title="Recommender System", layout="wide")

st.title("Amazon Products Recommender System")
st.markdown("""
This application uses a Bipartite Network Projection to recommend products based on shared user ratings.
""")

# --- SECCION 1: Carga de Datos ---
st.sidebar.header("Configuration")
# TODO: Agrega aqui la logica para cargar tu modelo/grafo ya procesado
# Es recomendable procesar la proyeccion en el Jupyter Notebook y exportar el grafo .gpickle,
# para luego cargarlo directamente aqui en Streamlit y no recalcularlo cada vez.
# graph = nx.read_gpickle('mi_grafo_proyectado.gpickle') 

# --- SECCION 2: Interfaz Interactiva ---
st.subheader("Select a Target Product")

# TODO: Reemplaza esta lista de ejemplo con la lista de nodos/productos reales de tu red
nodos_disponibles = ['B00ELRTZ5Y', 'PRODUCT_B', 'PRODUCT_C'] 

col1, col2 = st.columns(2)

with col1:
    target_product = st.selectbox("Product ID", options=nodos_disponibles)

with col2:
    n_recommendations = st.slider("Number of recommendations (n)", min_value=1, max_value=10, value=4)


# --- SECCION 3: Logica de Recomendacion y Visualizacion ---
if st.button("Generate Recommendations"):
    st.write(f"Calculating Top {n_recommendations} recommendations for {target_product}...")
    
    # TODO: Implementa tu logica de recomendacion aqui usando `target_product` y `n_recommendations`
    # top_neighbors = get_top_n_recommendations(graph, target_product, n_recommendations)
    
    col_results, col_plot = st.columns([1, 2])
    
    with col_results:
        st.write("### Recommended Products")
        # TODO: Imprime/Muestra la tabla o lista de resultados
        
    with col_plot:
        st.write("### Network Visualization")
        fig, ax = plt.subplots(figsize=(8, 6))
        
        # TODO: Llama a tu funcion de plot usando networkx + matplotlib
        # plot_star_network(graph, target_product, top_neighbors, ax)
        
        # Mostrar el plot en streamlit
        st.pyplot(fig)
