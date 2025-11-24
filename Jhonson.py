import json
import networkx as nx
import matplotlib.pyplot as plt
import numpy as np

# Datos de entrada (JSON como string)
data_json = '''
{
  "personas": [
    {"name": "Ana", "calificaciones": [65, 75, 85, 95]}, 
    {"name": "Javi", "calificaciones": [60, 70, 68, 72]}, 
    {"name": "Gustavo", "calificaciones": [90, 80, 78, 82]},
    {"name": "Pablo", "calificaciones": [75, 85, 90, 80]},
    {"name": "Luisa", "calificaciones": [95, 92, 88, 90]},
    {"name": "Carlos", "calificaciones": [62, 58, 65, 70]}
  ]
}
'''

def generar_grafo_simple(json_data_str):
    """
    Crea un grafo conectando personas con el nodo de su promedio redondeado.
    Los nodos de promedio < 70 se colorean de rojo.
    """
    datos = json.loads(json_data_str)
    G = nx.Graph()
    
    # 1. Almacenar información de los nodos
    persona_nodos = [] # Para el layout visual (columna de Personas)
    colores_nodos = []
    
    # Este diccionario mapea el valor numérico del promedio al nombre único del nodo en el grafo
    # Ejemplo: {68: 'Promedio 68'}
    nodos_promedios_map = {} 

    print("--- Proceso de Análisis ---")
    
    # 2. Iterar sobre cada persona para construir el grafo
    for persona in datos["personas"]:
        nombre_persona = persona["name"]
        calificaciones = persona["calificaciones"]
        
        # Calcular y redondear el promedio
        promedio = int(np.mean(calificaciones))
        
        # 3. Definir el nombre del nodo de Promedio
        nombre_nodo_promedio = f"Promedio {promedio}"
        
        # 4. Agregar Nodos y Aristas (Conexiones)
        
        # Añadir la Persona (color verde claro)
        G.add_node(nombre_persona, tipo='Persona')
        persona_nodos.append(nombre_persona)
        colores_nodos.append('lightgreen')
        
        # Si el nodo de promedio no existe, lo creamos
        if promedio not in nodos_promedios_map:
            nodos_promedios_map[promedio] = nombre_nodo_promedio
            
            # Definir el color según la regla: rojo si promedio < 70
            color_promedio = 'red' if promedio < 70 else 'blue'
            
            G.add_node(nombre_nodo_promedio, tipo='Promedio', valor=promedio)
            colores_nodos.append(color_promedio)
            
            print(f"Promedio Único: {promedio} -> Color: {color_promedio}")
        
        # 5. Conectar la persona con su promedio
        G.add_edge(nombre_persona, nombre_nodo_promedio)
        
    print("---------------------------")
    
    # 6. Preparar y Dibujar el Grafo
    
    # Asegurarse de que la lista de colores esté en el mismo orden que los nodos de G
    colores_dibujo = [
        'lightgreen' if G.nodes[n].get('tipo') == 'Persona' 
        else ('red' if G.nodes[n].get('valor', 0) < 70 else 'blue') 
        for n in G.nodes()
    ]
    
    # Usar layout bipartito para organizar la red
    pos = nx.bipartite_layout(G, persona_nodos, align='horizontal')

    plt.figure(figsize=(12, 8))
    nx.draw(G, 
            pos, 
            with_labels=True, 
            node_size=2500, 
            node_color=colores_dibujo, 
            font_size=10, 
            font_weight='bold',
            edgecolors='black')
    
    plt.title("Grafo de Calificaciones y Promedios (Versión Simple)", fontsize=15)
    
    # Leyenda
    red_patch = plt.Line2D([0], [0], marker='o', color='w', label='Promedio < 70 (Rojo)', markerfacecolor='red', markersize=10)
    blue_patch = plt.Line2D([0], [0], marker='o', color='w', label='Promedio ≥ 70 (Azul)', markerfacecolor='blue', markersize=10)
    green_patch = plt.Line2D([0], [0], marker='o', color='w', label='Persona', markerfacecolor='lightgreen', markersize=10)
    plt.legend(handles=[green_patch, blue_patch, red_patch], loc='lower left')
    
    plt.show()

# Ejecutar la función
generar_grafo_simple(data_json)