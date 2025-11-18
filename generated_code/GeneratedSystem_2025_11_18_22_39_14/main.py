# Auto-generated LangGraph Orchestrator
from langgraph.graph import StateGraph, END

# Create a new LangGraph state graph
graph = StateGraph()

from companyprofileextractor import CompanyProfileExtractor
graph.add_node("CompanyProfileExtractor", CompanyProfileExtractor)
from marketanalysissynthesizer import MarketAnalysisSynthesizer
graph.add_node("MarketAnalysisSynthesizer", MarketAnalysisSynthesizer)
from investmentmemoformatter import InvestmentMemoFormatter
graph.add_node("InvestmentMemoFormatter", InvestmentMemoFormatter)
from feedbackenhancer import FeedbackEnhancer
graph.add_node("FeedbackEnhancer", FeedbackEnhancer)
from memovalidator import MemoValidator
graph.add_node("MemoValidator", MemoValidator)
from memodistributor import MemoDistributor
graph.add_node("MemoDistributor", MemoDistributor)
graph.add_edge("CompanyProfileExtractor", "MarketAnalysisSynthesizer")
graph.add_edge("MarketAnalysisSynthesizer", "InvestmentMemoFormatter")
graph.add_edge("InvestmentMemoFormatter", "FeedbackEnhancer")
graph.add_edge("FeedbackEnhancer", "MemoValidator")
graph.add_edge("MemoValidator", "MemoDistributor")
graph.set_entry_point("CompanyProfileExtractor")
graph.add_edge("MemoDistributor", END)

if __name__ == '__main__':
    result = graph.run({'input': 'start'})
    print(result)