import streamlit as st
from graph import extract_entities_and_relations, build_graph, draw_graph

st.set_page_config(page_title="Knowledge Graph", page_icon="🕸️")
st.title("🕸️ Knowledge Graph Builder")
st.markdown("Enter text and extract entities and relationships as a visual graph.")

default_text = """Elon Musk founded SpaceX in 2002. Tesla was co-founded by Elon Musk and Martin Eberhard. 
SpaceX is headquartered in Hawthorne, California. NASA partnered with SpaceX for the Artemis program. 
Apple was founded by Steve Jobs in Cupertino. Microsoft was founded by Bill Gates in Seattle."""

text = st.text_area("Input Text", value=default_text, height=200)

if st.button("Build Knowledge Graph", use_container_width=True):
    if not text.strip():
        st.warning("Please enter some text.")
    else:
        with st.spinner("Extracting entities and building graph..."):
            entities, relations = extract_entities_and_relations(text)
            G = build_graph(relations)

        st.markdown("---")

        col1, col2 = st.columns(2)
        col1.metric("Entities Found", len(entities))
        col2.metric("Relationships Found", len(relations))

        st.subheader("Extracted Entities")
        if entities:
            import pandas as pd
            df = pd.DataFrame(entities, columns=["Entity", "Type"])
            st.dataframe(df)

        st.subheader("Knowledge Graph")
        if len(G.nodes) > 0:
            fig = draw_graph(G)
            st.pyplot(fig)
        else:
            st.info("Not enough entities found to build a graph. Try adding more text.")

        st.subheader("Relationships")
        for src, tgt, label in relations:
            st.write(f"**{src}** → **{tgt}**")
