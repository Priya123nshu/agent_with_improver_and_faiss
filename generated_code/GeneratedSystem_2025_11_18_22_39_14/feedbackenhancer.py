from langgraph import Component
from typing import List, Dict, Any
from InvestmentMemoFormatter import InvestmentMemoFormatter

class FeedbackEnhancer(Component):
    """
    A component that enhances investment memos with user feedback by adding comments and emojis.

    Attributes:
        investment_memo (str): The original investment memo to be enhanced.
    """

    def __init__(self):
        super().__init__()
        self.formatter = InvestmentMemoFormatter()

    def enhance_memo(self, investment_memo: str) -> str:
        """
        Enhances the investment memo with comments and emojis based on user feedback.

        Args:
            investment_memo (str): The original investment memo.

        Returns:
            str: The enhanced investment memo.
        """
        try:
            # Example feedback processing (this should be replaced with actual logic)
            user_feedback = self.get_user_feedback(investment_memo)
            comments, emojis = self.process_feedback(user_feedback)
            
            # Format the investment memo with the comments and emojis
            enhanced_memo = self.formatter.format_memo(investment_memo, comments, emojis)
            return enhanced_memo

        except Exception as e:
            self.handle_error(e)
            return investment_memo  # Return the original memo in case of error

    def get_user_feedback(self, memo: str) -> Dict[str, Any]:
        """
        Simulate fetching user feedback for the given investment memo.

        Args:
            memo (str): The investment memo.

        Returns:
            Dict[str, Any]: A dictionary representing user feedback.
        """
        # Placeholder for actual feedback fetching logic
        return {"comments": ["Great potential!", "Needs more data."], "emojis": ["👍", "🤔"]}

    def process_feedback(self, feedback: Dict[str, Any]) -> (List[str], List[str]):
        """
        Processes user feedback to extract comments and emojis.

        Args:
            feedback (Dict[str, Any]): The user feedback to process.

        Returns:
            Tuple[List[str], List[str]]: A tuple containing comments and emojis.
        """
        comments = feedback.get("comments", [])
        emojis = feedback.get("emojis", [])
        return comments, emojis

    def handle_error(self, error: Exception) -> None:
        """
        Handles errors gracefully.

        Args:
            error (Exception): The exception that occurred.
        """
        print(f"Error occurred: {error}")

    def run(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        """
        Executes the component with the provided inputs.

        Args:
            inputs (Dict[str, Any]): A dictionary containing the input data.

        Returns:
            Dict[str, Any]: A dictionary containing the enhanced investment memo.
        """
        investment_memo = inputs.get('investment_memo', '')
        enhanced_investment_memo = self.enhance_memo(investment_memo)
        return {'enhanced_investment_memo': enhanced_investment_memo}