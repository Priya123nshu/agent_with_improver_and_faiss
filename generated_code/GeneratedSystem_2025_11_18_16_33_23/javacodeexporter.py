from langgraph import Component, Input, Output

class JavaCodeExporter(Component):
    def __init__(self):
        super().__init__()
        self.add_input(Input('refined_code', str))
        self.add_output(Output('export_status', str))
        self.feedback_integrator = self.get_dependency('FeedbackIntegrator')

    def export_code(self, refined_code: str, file_format: str, file_path: str) -> str:
        """Exports the refined Java code to the specified file format.
        
        Args:
            refined_code (str): The final refined Java code to export.
            file_format (str): The format to export the code to (e.g., 'java', 'txt').
            file_path (str): The file path where the code should be exported.
        
        Returns:
            str: A status message indicating the success or failure of the export.
        """
        try:
            with open(file_path, 'w') as file:
                if file_format.lower() == 'java':
                    file.write(refined_code)
                elif file_format.lower() == 'txt':
                    file.write(refined_code)
                else:
                    return "Unsupported file format."
            return "Export successful."
        except Exception as e:
            return f"Export failed: {str(e)}"

    def process(self):
        refined_code = self.inputs['refined_code']
        file_format = 'java'  # Define your desired format here
        file_path = 'output_code.java'  # Define your desired file path here
        
        export_status = self.export_code(refined_code, file_format, file_path)
        self.outputs['export_status'] = export_status

        # Optionally integrate feedback
        if export_status == "Export successful.":
            self.feedback_integrator.integrate_feedback(refined_code)