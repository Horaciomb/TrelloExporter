import os
import sys
import json
import glob
from dotenv import load_dotenv
from trello_importer import TrelloImporter

# Cargar variables de entorno del archivo .env
load_dotenv()

API_KEY = os.getenv("TRELLO_API_KEY")
TOKEN = os.getenv("TRELLO_TOKEN")
DEFAULT_BOARD_ID = os.getenv("TRELLO_BOARD_ID")
TEMPLATES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "templates")

def list_templates():
    """Busca y lista todos los archivos JSON de plantillas en la carpeta templates."""
    search_path = os.path.join(TEMPLATES_DIR, "*.json")
    files = glob.glob(search_path)
    return [os.path.basename(f) for f in files]

def select_template(templates):
    """Muestra un menú para elegir la plantilla en consola."""
    if not templates:
        print("❌ No se encontraron plantillas en la carpeta 'templates/'. Por favor añade algún archivo .json.")
        sys.exit(1)

    print("\n--- Plantillas Disponibles ---")
    for i, temp in enumerate(templates, 1):
        print(f"[{i}] {temp}")
    
    while True:
        try:
            choice = input(f"\nSelecciona una plantilla (1-{len(templates)}) [Default: 1]: ").strip()
            if not choice:
                return templates[0]
            idx = int(choice) - 1
            if 0 <= idx < len(templates):
                return templates[idx]
            else:
                print(f"Por favor selecciona un número entre 1 y {len(templates)}.")
        except ValueError:
            print("Entrada inválida. Ingresa un número.")

def main():
    # Validar credenciales base
    if not API_KEY or not TOKEN:
        print("❌ Error: TRELLO_API_KEY o TRELLO_TOKEN no están configurados en el archivo .env.")
        print("Copia .env.template a .env y rellena tus datos.")
        sys.exit(1)

    # 1. Seleccionar plantilla
    templates = list_templates()
    template_name = select_template(templates)
    template_path = os.path.join(TEMPLATES_DIR, template_name)
    
    print(f"📖 Cargando estructura de: {template_name}")
    try:
        with open(template_path, "r", encoding="utf-8") as f:
            estructura = json.load(f)
    except Exception as e:
        print(f"❌ Error al leer la plantilla: {e}")
        sys.exit(1)

    # 2. Configurar Board ID
    board_id = DEFAULT_BOARD_ID
    if board_id:
        confirm = input(f"¿Usar el Board ID configurado en .env ({board_id})? (S/n): ").strip().lower()
        if confirm == 'n':
            board_id = ""
            
    if not board_id:
        board_id = input("Ingresa el ID del tablero de Trello de destino: ").strip()
        if not board_id:
            print("❌ El Board ID es obligatorio para continuar.")
            sys.exit(1)

    # 3. Inicializar importación
    print("\n⚡ Conectando a Trello...")
    try:
        importer = TrelloImporter(api_key=API_KEY, token=TOKEN, board_id=board_id)
        board_name = importer.verify_connection()
        print(f"✅ Conectado exitosamente al tablero: {board_name}")
    except Exception as e:
        print(f"❌ Error de conexión: {e}")
        sys.exit(1)

    confirm_import = input(f"\n⚠️ ¿Estás seguro de que quieres importar la estructura de '{template_name}' en '{board_name}'? (s/N): ").strip().lower()
    if confirm_import != 's':
        print("Importación cancelada.")
        sys.exit(0)

    print("\n🚀 Iniciando importación...")
    try:
        importer.importar_estructura(estructura)
        print("\n🎉 ¡Listo! Estructura completa importada a Trello.")
    except Exception as e:
        print(f"\n❌ Ocurrió un error durante la importación: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
