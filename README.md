# 🌦️ Estación Meteorológica

Aplicación desarrollada en **Python** que permite consultar y comparar la previsión meteorológica de diferentes ciudades durante los próximos siete días, utilizando programación modular y estructuras de datos.

El programa obtiene las coordenadas geográficas de cada ciudad mediante la API de **Open-Meteo**, descarga los datos meteorológicos y organiza la información mediante listas, diccionarios y tuplas.

Al finalizar, genera un **informe en consola** y dos gráficas mediante la librería **Matplotlib**, mostrando una comparativa de las ciudades y la previsión detallada de la ciudad más cálida.

---

## 👤 Autor

**Nathalia Piñera Molina**

---

## 🛠️ Tecnologías utilizadas

- **Python 3.13:** lenguaje utilizado para desarrollar la lógica del programa.
- **Requests:** librería para realizar peticiones HTTP y obtener los datos de la API.
- **Matplotlib:** librería para generar y guardar gráficas.
- **Open-Meteo:** servicio utilizado para obtener las coordenadas geográficas y las previsiones meteorológicas.
- **Visual Studio Code:** entorno de desarrollo.
- **Git y GitHub:** control de versiones y almacenamiento del proyecto.

---

## 🎯 Funcionalidades

1. **Solicitud de ciudades:** permite introducir ciudades adicionales mediante teclado, separadas por comas.

2. **Normalización de datos:** elimina espacios innecesarios, entradas vacías y nombres duplicados.

3. **Control del número de ciudades:** limita las consultas a un máximo de ocho ciudades.

4. **Geolocalización:** obtiene el nombre, país, región, latitud y longitud de cada ciudad.

5. **Descarga de previsiones:** consulta los datos meteorológicos de los próximos siete días.

6. **Creación de fichas meteorológicas:** organiza los datos obtenidos mediante listas, diccionarios y tuplas.

7. **Formateo de fechas:** convierte las fechas recibidas de la API al formato `dd/mm/aaaa`.

8. **Cálculo de temperaturas:** obtiene la temperatura media, mínima y máxima de la semana.

9. **Cálculo de precipitaciones:** obtiene la lluvia acumulada e identifica el día más lluvioso.

10. **Ranking de ciudades:** ordena las ciudades de mayor a menor temperatura media semanal.

11. **Búsqueda de días:** permite buscar días según la descripción del tiempo, sin distinguir entre mayúsculas y minúsculas.

12. **Agrupación de fechas:** agrupa los días que presentan el mismo estado del tiempo.

13. **Control de errores:** gestiona los problemas de conexión y las ciudades que no se han podido localizar.

14. **Informe final:** muestra un resumen de los resultados obtenidos.

15. **Generación de gráficas:** representa visualmente los datos meteorológicos y guarda las imágenes en formato PNG.

---

## 📁 Estructura del proyecto

```text
Estacion_meteorologica/
│
├── estacion.py          # Programa principal
├── requirements.txt     # Dependencias del proyecto
└── README.md            # Documentación del proyecto
```

Durante el desarrollo y las ejecuciones del programa también pueden generarse los siguientes archivos y carpetas:

- `.venv/`: entorno virtual de Python.
- `__pycache__/`: caché generada automáticamente por Python.
- `comparativa.png`: gráfica comparativa de las temperaturas medias.
- `detalle_<nombre>.png`: gráfica detallada de la ciudad más cálida.

---

## 🌐 API utilizada

El programa utiliza la API pública y gratuita de [Open-Meteo](https://open-meteo.com/), que permite consultar datos meteorológicos sin necesidad de una clave de acceso.

Se utilizan dos servicios diferentes.

### 📍 API de geolocalización

Permite obtener la información geográfica de una ciudad a partir de su nombre.

```text
https://geocoding-api.open-meteo.com/v1/search
```

Los datos utilizados son:

- Nombre de la ciudad.
- País.
- Región.
- Latitud.
- Longitud.

### 🌤️ API de previsión meteorológica

Permite consultar la previsión meteorológica mediante las coordenadas obtenidas anteriormente.

```text
https://api.open-meteo.com/v1/forecast
```

| Parámetro | Descripción |
|---|---|
| `time` | Fecha de la previsión |
| `weather_code` | Código del estado del tiempo |
| `temperature_2m_max` | Temperatura máxima diaria |
| `temperature_2m_min` | Temperatura mínima diaria |
| `precipitation_sum` | Precipitación acumulada diaria |
| `forecast_days` | Número de días de previsión |
| `timezone` | Zona horaria |

---

## 💻 Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/nathaliapm2001/Estacion_meteorologica.git
```

### 2. Acceder a la carpeta del proyecto

```bash
cd Estacion_meteorologica
```

### 3. Crear el entorno virtual

```bash
python -m venv .venv
```

### 4. Activar el entorno virtual en Windows

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

### 6. Ejecutar el programa

```bash
python estacion.py
```

---

## 🧪 Ejemplo de funcionamiento

### 📥 Entrada de ciudades

El programa cuenta con cinco ciudades iniciales:

- Santiago de Compostela.
- Madrid.
- Barcelona.
- Sevilla.
- Bilbao.

El usuario puede añadir hasta tres ciudades adicionales o pulsar Enter para consultar únicamente las ciudades iniciales.

Ejemplo de entrada:

```text
Añade las ciudades separadas por comas: Sevilla, MADRID, Valencia, ciudadinventada
```

### 🔄 Procesamiento de datos

El programa realiza las siguientes operaciones:

- Elimina los espacios innecesarios.
- Convierte los nombres a minúsculas.
- Elimina las entradas vacías.
- Evita las ciudades duplicadas.
- Comprueba el límite máximo de ciudades.
- Consulta las coordenadas geográficas.
- Descarga las previsiones meteorológicas.
- Genera una ficha por cada ciudad obtenida.

En caso de que una ciudad no pueda localizarse, se muestra un aviso y se continúa con las demás consultas.

```text
AVISO: No se ha podido obtener la previsión de ciudadinventada
```

### ✅ Resultado

- Sevilla y Madrid no se han duplicado.
- Valencia se ha añadido correctamente.
- Se ha detectado una ciudad inexistente.
- Se han obtenido seis fichas meteorológicas.
- El programa ha continuado su ejecución correctamente.

---

## 📊 Informe en consola

### 📋 Ranking de temperaturas

Las ciudades se muestran ordenadas de mayor a menor temperatura media semanal.

| Nº | Ciudad | Media | Mínima | Máxima | Lluvia |
|---:|---|---:|---:|---:|---:|
| 1 | Valencia | 12.1 °C | 3.3 °C | 18.9 °C | 9.3 mm |
| 2 | Sevilla | 11.7 °C | 3.5 °C | 19.0 °C | 12.0 mm |
| 3 | Bilbao | 10.9 °C | 4.5 °C | 16.0 °C | 28.8 mm |
| 4 | Barcelona | 10.3 °C | 4.5 °C | 16.1 °C | 12.9 mm |
| 5 | Santiago de Compostela | 9.2 °C | 3.2 °C | 13.3 °C | 41.1 mm |
| 6 | Madrid | 6.1 °C | -0.3 °C | 13.5 °C | 22.5 mm |

*Los datos corresponden a una ejecución de prueba con la previsión del 12 al 18 de diciembre de 2026 y pueden variar según la información proporcionada por la API.*

### 🔎 Búsqueda de días

El programa permite buscar días según la descripción del tiempo en la ciudad con mayor temperatura media semanal.

La búsqueda admite fragmentos de texto y no distingue entre mayúsculas y minúsculas.

Ejemplo de búsqueda:

```text
Introduce el tiempo que quieres buscar: NUB
```

Resultado obtenido:

```text
Días encontrados en Valencia

12/12/2026 Parcialmente nuboso
15/12/2026 Nublado
16/12/2026 Nublado
```

### 📑 Resumen final

| Concepto | Resultado |
|---|---|
| Ciudades obtenidas | 6 |
| Ciudades no encontradas | ciudadinventada |
| Ciudad más cálida | Valencia - 12.1 °C |
| Ciudad más fría | Madrid - 6.1 °C |
| Ciudad más lluviosa | Santiago de Compostela - 41.1 mm |
| Día más lluvioso en esa ciudad | 17/12/2026 - 23.0 mm |

### 📅 Agrupación de fechas

Las fechas de la ciudad más cálida se agrupan según la descripción del estado del tiempo.

Ejemplo de agrupación en Valencia:

| Estado del tiempo | Fechas |
|---|---|
| Parcialmente nuboso | 12/12/2026 |
| Mayormente despejado | 13/12/2026, 14/12/2026 |
| Nublado | 15/12/2026, 16/12/2026 |
| Lluvia débil | 17/12/2026, 18/12/2026 |

---

## 📈 Gráficas con Matplotlib

Una vez finalizadas las consultas y los cálculos meteorológicos, el programa genera dos gráficas que se muestran en ventanas independientes y se guardan automáticamente en formato PNG.

### 📊 Gráfica comparativa de ciudades

Representa mediante un gráfico de barras la temperatura media semanal de cada ciudad, siguiendo el orden del ranking.

Cada barra utiliza un color diferente según la temperatura media.

| Temperatura media | Color |
|---|---|
| Igual o superior a 30 °C | 🔴 Rojo |
| Desde 20 °C hasta menos de 30 °C | 🟠 Naranja |
| Desde 10 °C hasta menos de 20 °C | 🟢 Verde |
| Inferior a 10 °C | 🔵 Azul claro |

La gráfica incluye:

- Título descriptivo.
- Nombre de las ciudades.
- Temperatura media en grados Celsius.
- Colores según los intervalos de temperatura.
- Nombres de las ciudades inclinados para facilitar su lectura.

Se guarda automáticamente como `comparativa.png`.

### 📉 Gráfica de detalle de la ciudad más cálida

Representa la evolución de las temperaturas y las precipitaciones durante los siete días de previsión de la ciudad con mayor temperatura media.

| Elemento | Representación |
|---|---|
| 🔴 Línea roja | Temperaturas máximas |
| 🔵 Línea azul | Temperaturas mínimas |
| 🟦 Barras azules | Precipitaciones diarias |
| Eje horizontal | Fechas |
| Eje vertical izquierdo | Temperatura en °C |
| Eje vertical derecho | Precipitaciones en mm |

La gráfica incluye el nombre de la ciudad, región, país, coordenadas geográficas y una leyenda para identificar los datos representados.

Se guarda automáticamente utilizando el nombre de la ciudad.

Ejemplo:

```text
detalle_Valencia.png
```

---

## 🧪 Casos de prueba

### 🟢 Prueba 1. Ejecución normal

Se ejecuta el programa dejando vacía la entrada de ciudades adicionales.

```text
Añade las ciudades separadas por comas:
```

**Resultado esperado**

- Consulta de las cinco ciudades iniciales.
- Obtención de las previsiones meteorológicas.
- Generación del ranking de temperaturas.
- Búsqueda y agrupación de días.
- Visualización del resumen final.
- Generación de las dos gráficas.

### 🟡 Prueba 2. Entrada con espacios, duplicados y ciudades inexistentes

Se introducen nombres con espacios innecesarios, mayúsculas, entradas vacías y ciudades repetidas.

```text
 Sevilla , MADRID,, A Coruña , ciudadinventada
```

**Resultado esperado**

- Eliminación de espacios innecesarios.
- Eliminación de entradas vacías.
- Eliminación de ciudades duplicadas.
- Incorporación de A Coruña.
- Aviso de ciudad inexistente.
- Continuación del programa sin interrupciones.

### 🔴 Prueba 3. Ejecución sin conexión a Internet

Se desactiva la conexión a Internet antes de ejecutar el programa.

**Resultado esperado**

- Control de las excepciones de conexión.
- Avisos de las ciudades que no se han podido consultar.
- Finalización controlada del programa.
- Ausencia de ventanas gráficas.
- Ausencia de errores de ejecución no controlados.

### 🔵 Prueba 4. Búsqueda sin coincidencias

Se introduce una descripción que no coincide con ningún estado del tiempo.

```text
Introduce el tiempo que quieres buscar: xyz
```

**Resultado esperado**

```text
AVISO: No se han encontrado coincidencias.
```

El programa continúa mostrando el resumen y las gráficas correspondientes.

---

## ⚠️ Consideraciones importantes

- Es necesario disponer de conexión a Internet para consultar las previsiones meteorológicas.
- El programa permite consultar un máximo de ocho ciudades, incluyendo las cinco iniciales.
- Las previsiones corresponden a los próximos siete días.
- Los datos meteorológicos pueden variar en cada ejecución.
- Si existen varias ciudades con el mismo nombre, se selecciona el primer resultado proporcionado por la API.
- Las imágenes generadas se guardan en la carpeta desde la que se ejecuta el programa.
- Las imágenes existentes con el mismo nombre se sobrescriben en las siguientes ejecuciones.
- El entorno virtual `.venv` no se incluye en el repositorio.
- Para finalizar la ejecución del programa es necesario cerrar ambas ventanas gráficas.

---