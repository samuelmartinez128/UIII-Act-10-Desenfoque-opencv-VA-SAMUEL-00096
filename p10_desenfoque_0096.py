# Samuel Martinez NC 0096
# 0. IMPORTACIÓN DE LIBRERÍAS - 0096
# ==============================================================================
import cv2  # Importa OpenCV para aplicar filtros de procesamiento de imágenes.
import numpy as np  # Importa NumPy para construir el kernel (matriz) de convolución.
import sys  # Importa Sys para cerrar el programa de forma segura si falta la imagen.

# ==============================================================================
# LECTURA DE LA IMAGEN ORIGINAL - 0096
# ==============================================================================
print("Cargando imagen original...")  # Muestra estado en consola.
img = cv2.imread('imagen-principal-0096.jpg')  # Lee tu imagen 'imagen-principal-0096.jpg' como matriz BGR.

if img is None:  # Verifica si la imagen no se encontró o tiene el nombre incorrecto.
    print("Error: No se encontró 'imagen-principal-0096.jpg' en la carpeta del proyecto.")  # Mensaje de alerta.
    sys.exit()  # Detiene la ejecución para evitar errores.

cv2.imshow('0. Imagen Original - 0096', img)  # Abre una ventana con la imagen sin modificar.
print("Presiona cualquier tecla sobre la imagen para aplicar el Filtro 1...")  # Instrucción al alumno.
cv2.waitKey(0)  # Pausa la ejecución hasta que presiones una tecla.

# ==============================================================================
# 1. DESENFOQUE GAUSSIANO (GAUSSIAN BLUR) - 0096
# ==============================================================================
# Utiliza una campana de Gauss: los píxeles del centro tienen mayor peso que los bordes.
# Ideal para suavizar ruido natural manteniendo mejor la estructura de los bordes.
print("\n1. Aplicando Desenfoque Gaussiano...")  # Indica el inicio del primer filtro.

# cv2.GaussianBlur(imagen, (ancho_kernel, alto_kernel), desviacion_estandar)
# Nota: El tamaño del kernel (15, 15) siempre debe ser de números impares y positivos.
gauss_img = cv2.GaussianBlur(img, (15, 15), 0)  # Aplica el suavizado gaussiano con matriz 15x15.

cv2.imshow('1. Desenfoque Gaussiano - 0096', gauss_img)  # Muestra el resultado en pantalla.
cv2.imwrite('1_desenfoque_gaussiano_0096.jpg', gauss_img)  # Guarda la imagen resultante en el disco.
print("Guardada como '1_desenfoque_gaussiano_0096.jpg'. Presiona una tecla...")  # Confirma el guardado.
cv2.waitKey(0)  # Espera interacción del usuario.

# ==============================================================================
# 2. CONVOLUCIÓN PERSONALIZADA (FILTER2D) - 0096
# ==============================================================================
# Desliza una matriz matemática (kernel) sobre cada píxel de la imagen para promediar vecinos.
print("\n2. Aplicando Convolución 2D...")  # Indica el inicio del segundo filtro.

# Creamos una matriz de 9x9 llena de unos (1) y la dividimos entre 81 (9*9=81) para normalizar.
# Dividir entre el total evita que la imagen se vuelva totalmente blanca (sobreexpuesta).
kernel = np.ones((9, 9), np.float32) / 81  # Define el kernel de promedio de 9x9.

# cv2.filter2D(imagen, profundidad_color, kernel) -> -1 mantiene la misma profundidad original.
conv_img = cv2.filter2D(img, -1, kernel)  # Aplica la operación matemática de convolución.

cv2.imshow('2. Convolucion (Kernel 9x9) - 0096', conv_img)  # Muestra la imagen convolucionada.
cv2.imwrite('2_convolucion_0096.jpg', conv_img)  # Guarda el archivo en la carpeta del proyecto.
print("Guardada como '2_convolucion_0096.jpg'. Presiona una tecla...")  # Confirma el guardado.
cv2.waitKey(0)  # Espera interacción del usuario.

# ==============================================================================
# 3. DESENFOQUE DE CAJA (BOX FILTER / BLUR PROMEDIO) - 0096
# ==============================================================================
# Calcula el promedio aritmético simple de todos los píxeles dentro de una caja (ventana).
print("\n3. Aplicando Desenfoque de Caja...")  # Indica el inicio del tercer filtro.

# cv2.blur(imagen, (ancho_caja, alto_caja)) -> Promedia una vecindad de 15x15 píxeles.
box_img = cv2.blur(img, (15, 15))  # Aplica el filtro de caja de 15x15.

cv2.imshow('3. Desenfoque de Caja (Blur) - 0096', box_img)  # Muestra el resultado del desenfoque de caja.
cv2.imwrite('3_desenfoque_caja_0096.jpg', box_img)  # Guarda el resultado en el disco.
print("Guardada como '3_desenfoque_caja_0096.jpg'. Presiona una tecla...")  # Confirma el guardado.
cv2.waitKey(0)  # Espera interacción del usuario.

# ==============================================================================
# 4. DESENFOQUE DE MEDIANA (MEDIAN BLUR) - 0096
# ==============================================================================
# Ordena los valores de los píxeles vecinos y elige el valor central (la mediana estadística).
# Es el mejor filtro para eliminar ruido tipo "sal y pimienta" (puntos blancos y negros).
print("\n4. Aplicando Desenfoque de Mediana...")  # Indica el inicio del cuarto filtro.

# cv2.medianBlur(imagen, tamano_apertura) -> El número (15) debe ser un entero impar mayor a 1.
median_img = cv2.medianBlur(img, 15)  # Aplica el filtro de mediana con vecindad de 15.

cv2.imshow('4. Desenfoque de Mediana - 0096', median_img)  # Muestra el efecto tipo "pintura al óleo".
cv2.imwrite('4_desenfoque_mediana_0096.jpg', median_img)  # Guarda el resultado final en disco.
print("Guardada como '4_desenfoque_mediana_0096.jpg'. Presiona una tecla para salir...")  # Confirma guardado.
cv2.waitKey(0)  # Espera la última tecla antes de cerrar.

# ==============================================================================
# CIERRE Y LIMPIEZA DE MEMORIA - 0096
# ==============================================================================
cv2.destroyAllWindows()  # Cierra todas las ventanas abiertas de OpenCV.
print("\n¡Práctica 0096 completada! Revisa las 4 imágenes generadas en tu carpeta.")  # Mensaje final.
print(" Samuel Martinez NC 0096")