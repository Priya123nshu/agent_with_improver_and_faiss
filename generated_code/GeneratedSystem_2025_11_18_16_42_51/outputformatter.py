from langgraph import Component, Input, Output, Dependency

class OutputFormatter(Component):
    def __init__(self):
        super().__init__()
        self.add_input('validation_report', str)
        self.add_input('commented_java_code', str)
        self.add_output('final_output', str)
        self.add_dependency(Dependency('CodeValidator'))

    def process(self) -> None:
        try:
            validation_report = self.get_input('validation_report')
            commented_java_code = self.get_input('commented_java_code')

            if not validation_report or not commented_java_code:
                raise ValueError("Both validation_report and commented_java_code must be provided.")

            self.set_output('final_output', self.format_output(validation_report, commented_java_code))
        
        except Exception as e:
            self.handle_error(e)

    @staticmethod
    def format_output(validation_report: str, commented_java_code: str) -> str:
        """Formats the final output by consolidating the validation report and commented Java code."""
        return f"Validation Report:\n{validation_report}\n\nCommented Java Code:\n{commented_java_code}"

    def handle_error(self, error: Exception) -> None:
        """Handles errors gracefully during the process."""
        self.set_output('final_output', f"An error occurred: {str(error)}")