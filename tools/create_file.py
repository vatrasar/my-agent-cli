import os

class CreateFileTool:
    def __init__(self):
        self.name = "create_file"

    def execute(self, args):
        directory = args.get("directory")
        filename = args.get("filename")

        if not directory or not filename:
            return "Błąd: Brak wymaganych argumentów (directory, filename)."

        try:
            # Check if directory exists
            if not os.path.isdir(directory):
                return f"Błąd: Katalog '{directory}' nie istnieje."

            file_path = os.path.join(directory, filename)
            
            # Create/Replace with an empty file
            with open(file_path, 'w', encoding='utf-8') as f:
                pass
            
            return f"Sukces: Pusty plik '{filename}' został utworzony/zastąpiony w '{directory}'."
        except PermissionError:
            return f"Błąd: Brak uprawnień do zapisu w '{directory}'."
        except Exception as e:
            return f"Wystąpił nieoczekiwany błąd: {e}"

    def get_name(self):
        return self.name

    def get_tool_description(self):
        return {
            'type': 'function',
            'function': {
                'name': self.name,
                'description': 'Tworzy nowy pusty plik lub zastępuje istniejący w podanym folderze.',
                'parameters': {
                    'type': 'object',
                    'properties': {
                        'directory': {
                            'type': 'string',
                            'description': 'Ścieżka do folderu, w którym plik ma zostać utworzony.',
                        },
                        'filename': {
                            'type': 'string',
                            'description': 'Nazwa nowego pliku.',
                        },
                    },
                    'required': ['directory', 'filename'],
                },
            },
        }
