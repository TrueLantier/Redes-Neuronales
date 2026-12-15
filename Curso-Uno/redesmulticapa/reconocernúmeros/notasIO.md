Para trabajar con rutas en Python te recomiendo utilizar `pathlib`. Es la alternativa moderna a trabajar directamente con cadenas de texto o utilizar `os.path`.

Además, tiene una ventaja importante: permite construir rutas, comprobar si existen, recorrer directorios y abrir archivos mediante objetos `Path`.

Vamos con tu ejemplo.

## **1. Entender las rutas relativas y absolutas**

Imagina esta estructura:

```
Curso-Uno/
│
├── main.py
│
├── otro_directorio/
│   └── entrenar.py
│
└── adaline/
    └── reconocimientonúmeros/
        └── mis_numeros/
            ├── numero1.png
            ├── numero2.png
            └── numero3.png
```

Quieres acceder a `mis_numeros` desde `entrenar.py`.

Hay dos conceptos importantes:

- **Ruta absoluta:** indica la ubicación completa desde la raíz del sistema de archivos.
- **Ruta relativa:** indica la ubicación respecto a otro directorio.

Por ejemplo:

```
/home/usuario/Curso-Uno/adaline/reconocimientonúmeros/mis_numeros
```

Es una ruta absoluta.

En cambio:

```
../adaline/reconocimientonúmeros/mis_numeros
```

Es una ruta relativa respecto a `otro_directorio`.

`..` significa subir un nivel en la jerarquía de directorios.

## **2. Utilizando pathlib**

Primero importamos la clase:

```
from pathlib import Path
```

### **Obtener el directorio actual**

```
ruta = Path.cwd()print(ruta)
```

`cwd()` significa *Current Working Directory*.

Devuelve el directorio de trabajo actual del proceso Python.

¡Cuidado! No necesariamente es el directorio donde está guardado el archivo `.py`. Depende de desde dónde se haya iniciado el programa o de la configuración del IDE.

### **Obtener el directorio del propio archivo**

Esto probablemente te resulte más útil:

```
from pathlib import Pathruta_archivo = Path(__file__).resolve()print(ruta_archivo)
```

- `__file__`: indica la ubicación del archivo Python actual.
- `resolve()`: obtiene una ruta absoluta normalizada.

Si quieres solamente el directorio donde está el archivo:

```
directorio_actual = Path(__file__).resolve().parent
```

`parent` devuelve el directorio padre de una ruta.

## **3. Construir la ruta de tus imágenes**

Supongamos que `entrenar.py` está dentro de `otro_directorio`.

Podrías hacer:

```
from pathlib import Pathdirectorio_actual = Path(__file__).resolve().parentruta_imagenes = (    directorio_actual    / ".."    / "adaline"    / "reconocimientonúmeros"    / "mis_numeros").resolve()print(ruta_imagenes)
```

Fíjate en algo interesante:

```
directorio_actual / ".." / "adaline"
```

No necesitas concatenar cadenas ni preocuparte por las barras `/` o `\` de Linux y Windows. `pathlib` se encarga de ello.

## **4. ¿Cómo utilizo esa ruta?**

Una vez tienes el objeto `Path`, puedes trabajar directamente con él.

**Comprobar si existe el directorio:**

```
if ruta_imagenes.exists():    print("El directorio existe")
```

**Comprobar que es un directorio:**

```
if ruta_imagenes.is_dir():    print("Es un directorio")
```

**Obtener todas las imágenes PNG:**

```
imagenes = list(ruta_imagenes.glob("*.png"))for imagen in imagenes:    print(imagen)
```

**Obtener todos los archivos de imagen, incluyendo subdirectorios:**

```
imagenes = list(ruta_imagenes.rglob("*.png"))
```

**Abrir una imagen:**

```
from PIL import Imageimagen = Image.open(ruta_imagenes / "numero1.png")
```

Esto es especialmente útil para tus proyectos de reconocimiento de números, porque puedes pasar directamente los objetos `Path` a muchas librerías de Python.

## **5. Algunos métodos de pathlib que deberías conocer**

| Método / atributo | Función                                     |
| ----------------- | ------------------------------------------- |
| `Path.cwd()`      | Obtiene el directorio de trabajo.           |
| `Path(__file__)`  | Obtiene la ruta del archivo actual.         |
| `.resolve()`      | Resuelve la ruta absoluta.                  |
| `.parent`         | Obtiene el directorio padre.                |
| `.name`           | Obtiene el nombre del archivo o directorio. |
| `.suffix`         | Obtiene la extensión.                       |
| `.exists()`       | Comprueba si existe.                        |
| `.is_file()`      | Comprueba si es un archivo.                 |
| `.is_dir()`       | Comprueba si es un directorio.              |
| `.glob()`         | Busca archivos según un patrón.             |
| `.rglob()`        | Busca recursivamente.                       |
| `.mkdir()`        | Crea un directorio.                         |

## **6. Una recomendación para tus proyectos**

Yo establecería una pequeña convención:

- Utilizar `Path(__file__).resolve().parent` cuando necesites localizar recursos respecto al propio archivo Python.
- Utilizar `Path.cwd()` cuando realmente necesites conocer desde dónde se está ejecutando el programa.
- Construir las rutas con `/` entre objetos `Path`, nunca concatenando cadenas manualmente.

**¿Por qué esta distinción es importante?**

Imagina que ejecutas tu programa desde IntelliJ/PyCharm, desde una terminal o desde otro directorio. El directorio de trabajo puede cambiar, pero la ubicación del archivo Python no tiene por qué hacerlo.

Para cargar datasets, imágenes, configuraciones y otros recursos de un proyecto, normalmente es más robusto construir las rutas a partir de `__file__`.

**Una pregunta para comprobar tu comprensión:**

Si `entrenar.py` está en:

```
Curso-Uno/adaline/entrenamiento/entrenar.py
```

Y las imágenes están en:

```
Curso-Uno/adaline/datasets/numeros/
```

¿Cuántas veces tendrías que utilizar `..` para llegar desde `entrenamiento` hasta `adaline`? ¿Cómo construirías la ruta con `pathlib`?

Es un ejercicio sencillo, pero te ayudará a dominar la navegación por directorios.