from langgraph import Component, Input, Output
from typing import Dict, Any

class InvestmentMemoFormatter(Component):
    def __init__(self):
        super().__init__()
        self.dependencies = ['CompanyProfileExtractor', 'MarketAnalysisSynthesizer']
        self.inputs = ['company_profile', 'market_analysis']
        self.outputs = ['investment_memo']

    def format_investment_memo(self, company_profile: Dict[str, Any], market_analysis: Dict[str, Any]) -> str:
        """
        Formats the investment memo using the provided company profile and market analysis.

        Args:
            company_profile (Dict[str, Any]): A dictionary containing company profile information.
            market_analysis (Dict[str, Any]): A dictionary containing market analysis data.

        Returns:
            str: A formatted investment memo.
        """
        try:
            company_name = company_profile.get('name', 'Unknown Company')
            company_description = company_profile.get('description', 'No description available.')
            market_trends = market_analysis.get('trends', 'No trends available.')
            market_opportunities = market_analysis.get('opportunities', 'No opportunities available.')
            
            investment_memo = (
                f"Investment Memo for {company_name}\n"
                f"{'=' * (len(company_name) + 17)}\n\n"
                f"Company Overview:\n"
                f"{company_description}\n\n"
                f"Market Analysis:\n"
                f"Trends: {market_trends}\n"
                f"Opportunities: {market_opportunities}\n"
            )
            return investment_memo

        except Exception as e:
            return f"Error formatting investment memo: {str(e)}"

    def run(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        """
        Executes the component functionality.

        Args:
            inputs (Dict[str, Any]): A dictionary containing the inputs to the component.

        Returns:
            Dict[str, Any]: A dictionary containing the output investment memo.
        """
        company_profile = inputs.get('company_profile')
        market_analysis = inputs.get('market_analysis')

        if company_profile is None or market_analysis is None:
            raise ValueError("Both company_profile and market_analysis must be provided.")

        investment_memo = self.format_investment_memo(company_profile, market_analysis)
        return {'investment_memo': investment_memo}