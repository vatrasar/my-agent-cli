class WeatherTool:
    def __init__(self):
        self.name="get_current_weather"
    def execute(self, args):
        city=args["city"]
        if city == "Warsaw":
            return "Dzisiaj pada deszcz"
        elif city == "London":
            return "Dzisiaj pada deszcz"
        elif city == "New York":
            return "Dzisiaj pada deszcz"
        else:
            return "Nieznany miasto"
    def get_name(self):
        return self.name
    def get_tool_description(self):
        return {
                'type': 'function',
                'function': {
                    'name': self.name,
                    'description': 'Pobiera aktualną pogodę dla podanego miasta. Używaj tylko wtedy, gdy użytkownik wyraźnie zapyta o pogodę w konkretnym mieście.',
                    'parameters': {
                        'type': 'object',
                        'properties': {
                            'city': {
                                'type': 'string',
                                'description': 'Nazwa miasta, nazwa ma być w języku angielskim',
                            },
                        },
                        'required': ['city'],
                    },
                },
            }