# Recommender System using a Bipartite Network Projection

## Project Overview
This project involves constructing a recommender system by modeling user-product interactions as a bipartite network. Users and products form two disjoint vertex groups connected by rating edges. Through bipartite projection, a weighted product network is created, linking products based on common user recommendations.

This practical application of network analysis in Artificial Intelligence will take an initial product node and recommend its top `n` neighbors (products with the highest weights), visualizing the relationships as a star network.

## Objectives
1. **Network Construction & Projection:** Construct a bipartite network from the Amazon Reviews dataset and perform a projection to create a weighted unipartite product network, capturing relationships based on shared user ratings.
2. **Recommendation Algorithm:** Develop an algorithm that selects a product and returns its top `n` neighboring products, ranked by edge weight.
3. **Interactive UI (Streamlit & Jupyter):** Build an interactive visual interface to easily interact with the recommendation model, manipulating the selected node and the numbers of neighbors to view.

## Workflow & Steps

### 1. Data Preparation
- **Dataset:** [Amazon Reviews Kaggle Dataset](https://www.kaggle.com/code/saurav9786/recommender-system-using-amazon-reviews)
- **Goals:** Load the dataset (User IDs, Product IDs, and Ratings).
- **Trimming:** Trim the dataset for efficiency by keeping only 5-star reviews or filtering by a specific degree (minimum connections) to focus on strong recommendations and maintain a manageable network size.

### 2. Bipartite Network and Projection
- **Construction:** Build a bipartite graph with users (U) and products (V) as nodes. Edges represent the ratings.
- **Biadjacency Matrix:** Compute the biadjacency matrix linking users to products.
- **Projection:** Project into a product-to-product adjacency matrix. Edge weights between products $v_i$ and $v_j$ equal the number of common users rating both.
- The resulting matrix is symmetric, reflecting mutual recommendation strength.

### 3. Recommendation System
- **Logic:** From the unipartite product network, select a product node (e.g., `B00ELRTZ5Y`).
- Identify its top `n` neighbors (e.g., `n=4`) based on the highest edge weights.
- **Output:** Return a list of these neighbors (product IDs and weights).

### 4. Visualization and Interface
- **Tools:** Use Python libraries like `networkx` for graph operations, and `matplotlib` for plotting the star networks.
- **Streamlit Web App:** In addition to Jupyter visualizations, implement a Streamlit interface that hosts the model to allow comfortable, real-time adjustments of the chosen product and the number of recommendations `n` using native UI components.

## Deliverables
- A `.ipynb` **Jupyter Notebook** containing the code, well-documented comments, outputs, and exploratory analysis.
- A **Streamlit App** (`app.py`) script providing a clean user interface to demo the recommender system graphically.
- A `.html` export of the notebook for static viewing.

## Getting Started / Tools & Requirements
- **Python 3**
- `pandas` (for data handling)
- `networkx` (for graph construction and bipartite logic)
- `matplotlib` / `plotly` (for visualization)
- `ipywidgets` (for Jupyter Notebook drop-down UI components)
- `streamlit` (for creating the interactive web application)
