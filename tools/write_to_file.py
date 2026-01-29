import os

class WriteToFileTool:
    def __init__(self):
        self.name = "write_to_file"

    def execute(self, args):
        path = args.get("path")
        content = args.get("content")

        if not path or content is None:
            return "Błąd: Brak wymaganych argumentów (path, content)."

        try:
            # Check if directory exists
            directory = os.path.dirname(path)
            if directory and not os.path.exists(directory):
                return f"Błąd: Katalog '{directory}' nie istnieje."

            # Write content to file
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            return f"Sukces: Zawartość została zapisana do pliku '{path}'."
        except PermissionError:
            return f"Błąd: Brak uprawnień do zapisu w '{path}'."
        except Exception as e:
            return f"Wystąpił nieoczekiwany błąd: {e}"

    def get_name(self):
        return self.name

    def get_tool_description(self):
        return {
            'type': 'function',
            'function': {
                'name': self.name,
                'description': 'Zapisuje podaną zawartość do pliku (zastępuje istniejącą zawartość).',
                'parameters': {
                    'type': 'object',
                    'properties': {
                        'path': {
                            'type': 'string',
                            'description': 'Ścieżka do pliku, do którego ma zostać zapisana zawartość.',
                        },
                        'content': {
                            'type': 'string',
                            'description': 'Zawartość do zapisania w pliku.',
                        },
                    },
                    'required': ['path', 'content'],
                },
            },
        }
