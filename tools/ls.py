import os

class LsTool:
    def __init__(self):
        self.name = "ls_directory"

    def execute(self, args):
        path = args.get("path")
        if not path:
            return "Błąd: Brak wymaganej ścieżki (path)."
        try:
            # List files and directories
            items = os.listdir(path)
            
            if not items:
                return f"Katalog '{path}' jest pusty."
            
            return "\n".join(items)
        except FileNotFoundError:
            return f"Błąd: Nie znaleziono katalogu '{path}'."
        except PermissionError:
            return f"Błąd: Brak uprawnień do katalogu '{path}'."
        except Exception as e:
            return f"Wystąpił nieoczekiwany błąd: {e}"

    def get_name(self):
        return self.name

    def get_tool_description(self):
        return {
            'type': 'function',
            'function': {
                'name': self.name,
                'description': 'Wyświetla listę plików i folderów w podanej ścieżce (działa jak linuxowe ls).',
                'parameters': {
                    'type': 'object',
                    'properties': {
                        'path': {
                            'type': 'string',
                            'description': 'Ścieżka do folderu, który ma zostać przeszukany. Użyj "." dla obecnego folderu.',
                        },
                    },
                    'required': ['path'],
                },
            },
        }
