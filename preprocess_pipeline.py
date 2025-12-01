# preprocess_pipeline.py (Industrial / Pipeline)

import ast
import javalang
import networkx as nx
from pycparser import c_parser, c_ast
from clang import cindex
import numpy as np

# ------------------- Python -------------------
def python_preprocess(code):
    tree = ast.parse(code)
    G = nx.DiGraph()
    name_map = {}
    counter = 0
    imports = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for n in node.names:
                imports.append(n.name)
        elif isinstance(node, ast.ImportFrom):
            imports.append(node.module)

    def add_nodes(node, parent=None):
        nonlocal counter
        node_id = str(id(node))
        label = type(node).__name__
        if isinstance(node, ast.Name):
            if node.id not in name_map:
                name_map[node.id] = f"var{counter}"
                counter += 1
            label += f":{name_map[node.id]}"
        elif isinstance(node, ast.FunctionDef):
            if node.name not in name_map:
                name_map[node.name] = f"func{counter}"
                counter += 1
            label += f":{name_map[node.name]}"
        G.add_node(node_id, label=label)
        if parent:
            G.add_edge(parent, node_id)
        for child in ast.iter_child_nodes(node):
            add_nodes(child, node_id)

    add_nodes(tree)
    return G, imports

# ------------------- Java -------------------
def java_preprocess(code):
    tree = javalang.parse.parse(code)
    G = nx.DiGraph()
    imports = []
    name_map = {}
    counter = 0

    for path, node in tree.filter(javalang.tree.Import):
        imports.append(node.path)

    def add_nodes(node, parent=None):
        nonlocal counter
        node_id = str(id(node))
        label = type(node).__name__
        if isinstance(node, javalang.tree.MethodDeclaration):
            if node.name not in name_map:
                name_map[node.name] = f"func{counter}"
                counter += 1
            label += f":{name_map[node.name]}"
        elif isinstance(node, javalang.tree.VariableDeclarator):
            if node.name not in name_map:
                name_map[node.name] = f"var{counter}"
                counter += 1
            label += f":{name_map[node.name]}"
        G.add_node(node_id, label=label)
        if parent:
            G.add_edge(parent, node_id)
        if hasattr(node, 'children'):
            for child in node.children:
                if isinstance(child, list):
                    for c in child:
                        if isinstance(c, javalang.ast.Node):
                            add_nodes(c, node_id)
                elif isinstance(child, javalang.ast.Node):
                    add_nodes(child, node_id)
    add_nodes(tree)
    return G, imports

# ------------------- C -------------------
def c_preprocess(code):
    parser = c_parser.CParser()
    tree = parser.parse(code)
    G = nx.DiGraph()
    name_map = {}
    counter = 0
    imports = []

    def add_nodes(node, parent=None):
        nonlocal counter
        node_id = str(id(node))
        label = type(node).__name__
        if isinstance(node, c_ast.ID):
            if node.name not in name_map:
                name_map[node.name] = f"var{counter}"
                counter += 1
            label += f":{name_map[node.name]}"
        elif isinstance(node, c_ast.FuncDef):
            if node.decl.name not in name_map:
                name_map[node.decl.name] = f"func{counter}"
                counter += 1
            label += f":{name_map[node.decl.name]}"
        G.add_node(node_id, label=label)
        if parent:
            G.add_edge(parent, node_id)
        for _, child in node.children():
            add_nodes(child, node_id)

    add_nodes(tree)
    return G, imports

# ------------------- C++ -------------------
def cpp_preprocess(code, clang_args=None):
    if clang_args is None:
        clang_args = ['-std=c++17']
    index = cindex.Index.create()
    with open('temp.cpp', 'w') as f:
        f.write(code)
    tu = index.parse('temp.cpp', args=clang_args)
    G = nx.DiGraph()
    name_map = {}
    counter = 0
    imports = []

    def add_nodes(node, parent=None):
        nonlocal counter
        node_id = str(id(node))
        label = node.kind.name
        if node.kind.name in ['FUNCTION_DECL', 'VAR_DECL']:
            if node.spelling not in name_map:
                if node.kind.name == 'FUNCTION_DECL':
                    name_map[node.spelling] = f"func{counter}"
                else:
                    name_map[node.spelling] = f"var{counter}"
                counter += 1
            label += f":{name_map[node.spelling]}"
        G.add_node(node_id, label=label)
        if parent:
            G.add_edge(parent, node_id)
        for child in node.get_children():
            add_nodes(child, node_id)

    add_nodes(tu.cursor)
    return G, imports

# ------------------- Main Pipeline -------------------
def preprocess_pipeline(lang, code):
    lang = lang.lower()
    if lang == "python":
        return python_preprocess(code)
    elif lang == "java":
        return java_preprocess(code)
    elif lang == "c":
        return c_preprocess(code)
    elif lang == "c++":
        return cpp_preprocess(code)
    else:
        raise ValueError("Language not supported.")

# ------------------- Graph to Embeddings -------------------
def graph_to_embeddings(G, dim=64):
    """Convert graph nodes to embeddings (for Encoder input)"""
    nodes = list(G.nodes)
    embeddings = np.random.rand(len(nodes), dim)
    return embeddings

# ------------------- Example Usage -------------------
if __name__ == "__main__":
    lang = input("Enter language (python/java/c/c++): ").lower()
    print("Enter your code (end with blank line):")
    lines = []
    while True:
        line = input()
        if line.strip() == "":
            break
        lines.append(line)
    code_snippet = "\n".join(lines)

    # Preprocessing
    graph, imports = preprocess_pipeline(lang, code_snippet)

    # Graph embeddings for Encoder
    embeddings = graph_to_embeddings(graph)

    # Industrial-style output
    print("\n--- Industrial Preprocessing Output ---")
    print("Graph embeddings shape:", embeddings.shape)
    print("Number of nodes in AST:", graph.number_of_nodes())
    print("Number of edges in AST:", graph.number_of_edges())
    print("Dependencies / Imports:", imports)
