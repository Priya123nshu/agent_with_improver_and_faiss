from langgraph import Component
from typing import Dict, Any
import openai

class DocumentationGenerator(Component):
    def __init__(self, llm_model: str = "gpt-4"):
        super().__init__()
        self.llm_model = llm_model

    def generate_documentation(self, java_code: str) -> str:
        prompt = f"Generate documentation for the following Java code:\n\n{java_code}\n\nDocumentation:"
        try:
            response = openai.ChatCompletion.create(
                model=self.llm_model,
                messages=[{"role": "user", "content": prompt}]
            )
            documentation = response['choices'][0]['message']['content']
            return documentation
        except Exception as e:
            return f"Error generating documentation: {str(e)}"

    def execute(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        java_code = inputs.get('java_code', "")
        if not java_code:
            return {'documentation': 'No Java code provided.'}
        
        documentation = self.generate_documentation(java_code)
        return {'documentation': documentation}