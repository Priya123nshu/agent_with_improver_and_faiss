from typing import Dict, Any, Tuple, List
import subprocess

class SyntaxValidator:
    def __init__(self):
        """Initializes the SyntaxValidator component."""
        pass

    def validate(self, java_code: str) -> Dict[str, Any]:
        """Validates the provided Java code for syntax correctness.

        Args:
            java_code (str): Java code snippet to be validated.

        Returns:
            Dict[str, Any]: A dictionary containing 'is_valid' indicating 
            if the code is syntactically correct, and 'errors' which is 
            a list of syntax errors if any.
        """
        result = {'is_valid': True, 'errors': []}

        # Write the Java code to a temporary file
        with open('TempValidator.java', 'w') as file:
            file.write(java_code)

        # Compile the Java code to check for syntax errors
        try:
            subprocess.run(['javac', 'TempValidator.java'], check=True, stderr=subprocess.PIPE)
        except subprocess.CalledProcessError as e:
            result['is_valid'] = False
            # Extract error messages from stderr
            error_messages = e.stderr.decode().strip().split('\n')
            result['errors'].extend(error_messages)

        # Clean up the temporary file
        subprocess.run(['rm', 'TempValidator.java'])

        return result