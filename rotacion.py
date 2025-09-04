import numpy as np

def rot_x(x_coord, y_coord, z_coord, angle):
    '''
    Realiza una rotación tridimensional alrededor del eje X.
    
    Parametros:
        x_coord (float): Componente x del vector de posición
        y_coord (float): Componente y del vector de posición
        z_coord (float): Componente z del vector de posición
        angle (float): Ángulo de rotación en radianes
        
    Returns:
        numpy.ndarray: Vector resultante después de la rotación
    '''
    vector_original = np.array([[x_coord], [y_coord], [z_coord]])
    
    matriz_rotacion = np.array([
        [1.0, 0.0, 0.0],
        [0.0, np.cos(angle), -np.sin(angle)],
        [0.0, np.sin(angle), np.cos(angle)]
    ])
    
    vector_rotado = matriz_rotacion @ vector_original
    return vector_rotado.flatten()

def rot_y(x_coord, y_coord, z_coord, angle):
    '''
    Ejecuta una rotación tridimensional alrededor del eje Y.
    
    Parametros:
        x_coord (float): Componente x del vector de posición
        y_coord (float): Componente y del vector de posición
        z_coord (float): Componente z del vector de posición
        angle (float): Ángulo de rotación en radianes
        
    Returns:
        numpy.ndarray: Vector resultante después de la rotación
    '''
    punto = np.array([x_coord, y_coord, z_coord])
    
    R_y = np.array([
        [np.cos(angle), 0.0, np.sin(angle)],
        [0.0, 1.0, 0.0],
        [-np.sin(angle), 0.0, np.cos(angle)]
    ])
    
    return R_y.dot(punto)

def rot_z(x_coord, y_coord, z_coord, angle):
    '''
    Aplica una rotación tridimensional alrededor del eje Z.
    
    Parametros:
        x_coord (float): Componente x del vector de posición
        y_coord (float): Componente y del vector de posición
        z_coord (float): Componente z del vector de posición
        angle (float): Ángulo de rotación en radianes
        
    Returns:
        numpy.ndarray: Vector resultante después de la rotación
    '''
    punto = np.array([[x_coord], [y_coord], [z_coord]])
    
    R_z = np.array([
        [np.cos(angle), -np.sin(angle), 0.0],
        [np.sin(angle), np.cos(angle), 0.0],
        [0.0, 0.0, 1.0]
    ])
    
    resultado = np.matmul(R_z, punto)
    return resultado.reshape(3)

def rotar(x_coord, y_coord, z_coord, angle, eje_rotacion):
    '''
    Función principal para rotar un punto alrededor de un eje específico.
    
    Parametros:
        x_coord (float): Coordenada x del punto
        y_coord (float): Coordenada y del punto
        z_coord (float): Coordenada z del punto
        angle (float): Ángulo de rotación en radianes
        eje_rotacion (str): Eje de rotación ('x', 'y' o 'z')
        
    Returns:
        numpy.ndarray: Vector con las coordenadas rotadas
        
    Raises:
        ValueError: Si el eje de rotación no es válido
    '''
    eje = eje_rotacion.strip().lower()
    
    if eje == 'x':
        return rot_x(x_coord, y_coord, z_coord, angle)
    elif eje == 'y':
        return rot_y(x_coord, y_coord, z_coord, angle)
    elif eje == 'z':
        return rot_z(x_coord, y_coord, z_coord, angle)
    else:
        raise ValueError("El eje de rotación debe ser 'x', 'y' o 'z'")

# Ejemplos de uso y pruebas
if _name_ == "_main_":
    # Definir punto de prueba y ángulo
    punto_prueba = (1.0, 2.0, 3.0)
    angulo_rotacion = np.pi / 3  # 60 grados
    
    print("=== PRUEBAS DE ROTACIÓN DE VECTORES ===")
    print(f"Punto original: {punto_prueba}")
    print(f"Ángulo de rotación: {angulo_rotacion:.3f} radianes")
    print()
    
    # Probar cada rotación individual
    resultado_x = rot_x(*punto_prueba, angulo_rotacion)
    print(f"Rotación en X: {resultado_x}")
    
    resultado_y = rot_y(*punto_prueba, angulo_rotacion)
    print(f"Rotación en Y: {resultado_y}")
    
    resultado_z = rot_z(*punto_prueba, angulo_rotacion)
    print(f"Rotación en Z: {resultado_z}")
    print()
    
    # Probar la función wrapper
    print("=== USANDO FUNCIÓN ROTAR ===")
    for eje in ['x', 'y', 'z']:
        resultado = rotar(*punto_prueba, angulo_rotacion, eje)
        print(f"Rotación en {eje.upper()}: {resultado}")
