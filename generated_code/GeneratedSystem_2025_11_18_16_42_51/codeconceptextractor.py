from langgraph import Component
from typing import List, Dict
import openai

class CodeConceptExtractor(Component):
    def __init__(self):
        super().__init__()
        openai.api_key = 'your-api-key-here'  # Ensure to set your OpenAI API key

    def extract_concepts(self, user_prompt: str) -> List[str]:
        """
        Extract key concepts and requirements from the user's assignment prompt.

        Args:
            user_prompt (str): The prompt provided by the user.

        Returns:
            List[str]: A list of extracted key concepts.
        """
        if not user_prompt:
            raise ValueError("User prompt must not be empty.")

        try:
            response = openai.ChatCompletion.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "user", "content": f"Extract key concepts from the following prompt: {user_prompt}"}
                ]
            )
            extracted_concepts = response['choices'][0]['message']['content'].strip().split('\n')
            return [concept.strip() for concept in extracted_concepts if concept.strip()]
        except Exception as e:
            raise RuntimeError(f"Error while extracting concepts: {str(e)}")

    def run(self, inputs: Dict[str, str]) -> Dict[str, List[str]]:
        """
        Execute the component with the given inputs.

        Args:
            inputs (Dict[str, str]): A dictionary containing the input parameters.

        Returns:
            Dict[str, List[str]]: A dictionary with the extracted concepts.
        """
        user_prompt = inputs.get('user_prompt', '')
        extracted_concepts = self.extract_concepts(user_prompt)
        return {'extracted_concepts': extracted_concepts}