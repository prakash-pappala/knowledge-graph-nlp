import spacy
import networkx as nx
import matplotlib.pyplot as plt

nlp = spacy.load("en_core_web_sm")


def extract_entities_and_relations(text):
    doc = nlp(text)
    entities = [(ent.text, ent.label_) for ent in doc.ents]
    relations = []
    for sent in doc.sents:
        sent_doc = nlp(sent.text)
        ents = [e for e in sent_doc.ents]
        if len(ents) >= 2:
            for i in range(len(ents) - 1):
                relations.append((ents[i].text, ents[i+1].text, sent.text[:50]))
    return entities, relations


def build_graph(relations):
    G = nx.DiGraph()
    for src, tgt, label in relations:
        G.add_edge(src, tgt, label=label)
    return G


def draw_graph(G):
    fig, ax = plt.subplots(figsize=(12, 8))
    pos = nx.spring_layout(G, seed=42)
    nx.draw_networkx_nodes(G, pos, node_color="steelblue", node_size=2000, ax=ax)
    nx.draw_networkx_labels(G, pos, font_color="white", font_size=9, ax=ax)
    nx.draw_networkx_edges(G, pos, arrows=True, arrowsize=20, edge_color="gray", ax=ax)
    ax.axis("off")
    plt.tight_layout()
    return fig
