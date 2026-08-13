# Trello Board Importer

Este proyecto te permite automatizar la creación de listas, tarjetas y listas de tareas (checklists) en tableros de Trello a partir de estructuras dinámicas configurables en archivos JSON (plantillas). Está preparado para guardarse y publicarse de forma segura en GitHub sin exponer tus credenciales.

## Estructura del Proyecto

```
TrelloExport/
├── .env                  # Archivo local con tus credenciales (NO se sube a GitHub)
├── .env.template         # Plantilla de variables de entorno para referencia
├── .gitignore            # Configuración para evitar subir credenciales u archivos temporales
├── requirements.txt      # Dependencias del proyecto
├── main.py               # Punto de entrada interactivo en consola
├── trello_importer.py    # Clase y lógica de importación
└── templates/            # Carpeta para almacenar tus tableros personalizados
    └── audiovisual_90_days.json  # Plantilla por defecto (90 días Unidad Audiovisual)
```

## Requisitos Previos

1. **Python 3.x** instalado.
2. Obtener tus credenciales de Trello:
   - **API Key**: Consíguela en [Trello App Key](https://trello.com/app-key).
   - **Token**: Genéralo desde la misma página de Trello App Key.
   - **Board ID**: Abre el tablero de Trello de destino, añade `.json` al final de la URL del navegador (ej. `https://trello.com/b/XYZ123/nombre-tablero.json`), y copia el valor de `id`.

## Instalación y Configuración

1. **Clonar o descargar** este repositorio.
2. Crear tu entorno virtual e instalar las dependencias:
   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Configurar tus variables de entorno:
   - Crea una copia del archivo `.env.template` y llámalo `.env`.
   - Edita el archivo `.env` agregando tu `TRELLO_API_KEY`, `TRELLO_TOKEN` y tu `TRELLO_BOARD_ID`.

## Cómo usar

1. Agrega cualquier plantilla nueva que desees en formato `.json` dentro de la carpeta `templates/`. Sigue la estructura de ejemplo:
   ```json
   {
     "Nombre de la Lista": {
       "Nombre de la Tarjeta": [
         "Subtarea 1",
         "Subtarea 2"
       ]
     }
   }
   ```
2. Ejecuta el script principal:
   ```powershell
   python main.py
   ```
3. El script listará las plantillas disponibles de forma interactiva en la consola, te preguntará si deseas utilizar el `Board ID` por defecto de tu archivo `.env` o ingresar uno nuevo, y finalmente importará la estructura seleccionada en el tablero elegido.

## Publicación en GitHub

El archivo `.gitignore` ya está configurado para que tus credenciales (`.env`) y la carpeta de entorno virtual (`venv/`) no se suban al repositorio público. Puedes subir con total tranquilidad el resto del código a GitHub:

```bash
git init
git add .
git commit -m "Initial commit: modular Trello Importer"
# Sigue las instrucciones de tu repositorio en GitHub para subir las ramas...
```
