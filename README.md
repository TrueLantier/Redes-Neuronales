# Redes neuronales - Aprendizaje

Repositorio dedicado al estudio y la experimentación con redes neuronales artificiales mediante implementaciones en Python. El objetivo es comprender cómo funcionan distintos modelos, cómo se entrenan y qué papel desempeñan sus componentes matemáticos y computacionales.

Aquí se reúnen explicaciones, apuntes, ejercicios e implementaciones desarrolladas durante el aprendizaje de modelos como el perceptrón, Adaline y las redes neuronales multicapa.

**Estado del contenido:** se han completado los ejercicios de Adaline y de una red neuronal multicapa para el reconocimiento de imágenes de dígitos manuscritos utilizando el conjunto de datos MNIST.

## Contenido

El material está organizado dentro de `Curso-Uno`:

```text
Curso-Uno/
├── adaline/
│   └── reconocimientonúmeros/
├── perceptrón/
│   ├── Explicación.md
│   ├── Perceptrón.md
│   ├── PerceptrónDos.md
│   ├── Perceptron.py
│   ├── PerceptronDos.py
│   ├── ReconocimientoNumeros.py
│   ├── ejercicio_7segmentos.py
│   ├── perceptron_numpy.py
│   └── perceptron_puro.py
└── redesmulticapa/
    ├── notas.md
    ├── xor_red_multicapa.py
    └── reconocernúmeros/
```

### 1. Perceptrón

Se incluyen distintas versiones del algoritmo del perceptrón, desde una implementación con Python puro hasta otras que utilizan NumPy para trabajar con vectores y matrices.

Entre los ejemplos y ejercicios disponibles se encuentran:

- Entrenamiento de un perceptrón para resolver la compuerta lógica OR.
- Comparación entre una implementación sin librerías externas y otra basada en NumPy.
- Clasificación de dígitos representados mediante un display de siete segmentos.
- Ejercicios de clasificación de números según distintas categorías: pares, mayores que cinco y primos.
- Notas explicativas sobre el funcionamiento y el entrenamiento del modelo.

### 2. Adaline

Se implementa la red Adaline (*Adaptive Linear Neuron*), un modelo que permite estudiar el aprendizaje mediante el ajuste de pesos basado en el error entre la salida lineal y el valor esperado.

El ejercicio de reconocimiento de imágenes utiliza el conjunto de datos MNIST para trabajar con imágenes de dígitos manuscritos como entradas numéricas y abordar un problema de clasificación supervisada.

### 3. Redes neuronales multicapa

Se incluyen implementaciones de redes neuronales multicapa para estudiar tanto problemas lógicos como tareas de reconocimiento de imágenes.

#### XOR

Se utiliza una red neuronal multicapa con arquitectura 2-2-1 para aprender la función lógica XOR.

La implementación permite estudiar explícitamente las principales etapas del entrenamiento:

- Propagación hacia delante (*forward propagation*).
- Función de activación tangente hiperbólica (`tanh`).
- Cálculo de la función de coste.
- Retropropagación del error (*backpropagation*).
- Actualización de pesos y sesgos mediante descenso del gradiente.

#### Reconocimiento de imágenes

También se implementa una red neuronal multicapa para reconocer dígitos manuscritos utilizando MNIST. Este ejercicio permite profundizar en el uso de arquitecturas con múltiples capas, la representación vectorial de imágenes y el entrenamiento de modelos para clasificación.

En conjunto, ambos ejercicios permiten estudiar las capacidades de las redes multicapa en problemas de distinta complejidad: desde el aprendizaje de relaciones lógicas hasta el reconocimiento de patrones en imágenes.

## Tecnologías

- **Python 3**
- **NumPy**, para operaciones con arrays, matrices y cálculos numéricos.
- **Pillow**, para el procesamiento y la manipulación de imágenes.

Algunos ejercicios del perceptrón están implementados con Python puro y no necesitan NumPy.

## Requisitos e instalación

Se recomienda utilizar un entorno virtual para mantener aisladas las dependencias del proyecto.

1. Clona el repositorio:

   ```bash
   git clone https://github.com/TrueLantier/Redes-Neuronales.git
   cd Redes-Neuronales
   ```

2. Crea y activa un entorno virtual (opcional, pero recomendado):

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   En Windows, utiliza:

   ```powershell
   .venv\\Scripts\\activate
   ```

3. Instala las dependencias:

   ```bash
   python -m pip install numpy pillow
   ```

## Ejecutar algunos ejemplos

Desde la raíz del repositorio, puedes ejecutar los siguientes programas.

**Perceptrón para la compuerta OR:**

```bash
python "Curso-Uno/perceptrón/Perceptron.py"
```

**Ejercicio de reconocimiento de números:**

```bash
python "Curso-Uno/perceptrón/ReconocimientoNumeros.py"
```

**Red multicapa para XOR:**

```bash
python "Curso-Uno/redesmulticapa/xor_red_multicapa.py"
```

Los ejercicios de reconocimiento de imágenes de Adaline y de la red multicapa se encuentran en sus respectivos directorios:

- `Curso-Uno/adaline/reconocimientonúmeros/`
- `Curso-Uno/redesmulticapa/reconocernúmeros/`

Consulta los archivos de cada directorio para identificar sus puntos de entrada y posibles requisitos adicionales. Los programas pueden ejecutarse de manera independiente.

## Propósito

Este repositorio tiene un enfoque principalmente educativo. Busca estudiar los fundamentos de las redes neuronales implementando sus algoritmos y operaciones de manera explícita, en lugar de depender desde el principio de frameworks de alto nivel.

El contenido puede ampliarse progresivamente con nuevos modelos, ejercicios, experimentos y explicaciones.
