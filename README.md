# Knowledge Graph Builder

Extract named entities and relationships from text and visualize them as an interactive knowledge graph using SpaCy and NetworkX.

## Setup

pip install -r requirements.txt
python -m spacy download en_core_web_sm

streamlit run app.py

## How it works

1. Enter any text
2. SpaCy extracts named entities and relationships
3. NetworkX builds a directed graph
4. Matplotlib visualizes the graph

## Stack

- SpaCy
- NetworkX
- Matplotlib
- Streamlit
