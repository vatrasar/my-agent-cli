import os

class OpenFileTool:
    def __init__(self):
        self.name = "open_file"

    def execute(self, args):
        path = args.get("path")
        if not path:
            return "Błąd: Brak wymaganej ścieżki (path)."
        
        try:
            if not os.path.isfile(path):
                return f"Błąd: '{path}' nie jest plikiem lub nie istnieje."
            
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            filename = os.path.basename(path)
            return f"<RequestedFileContent filename='{filename}'>\n{content}\n</RequestedFileContent>"
        except FileNotFoundError:
            return f"Błąd: Nie znaleziono pliku '{path}'."
        except PermissionError:
            return f"Błąd: Brak uprawnień do pliku '{path}'."
        except UnicodeDecodeError:
            return f"Błąd: Nie można odczytać pliku '{path}' (prawdopodobnie plik binarny)."
        except Exception as e:
            return f"Wystąpił nieoczekiwany błąd: {e}"

    def get_name(self):
        return self.name

    def get_tool_description(self):
        return {
            'type': 'function',
            'function': {
                'name': self.name,
                'description': 'Odczytuje zawartość podanego pliku.',
                'parameters': {
                    'type': 'object',
                    'properties': {
                        'path': {
                            'type': 'string',
                            'description': 'Ścieżka do pliku, który ma zostać odczytany.',
                        },
                    },
                    'required': ['path'],
                },
            },
        }
