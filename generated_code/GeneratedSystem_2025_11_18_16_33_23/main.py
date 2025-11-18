# Auto-generated LangGraph Orchestrator
from langgraph.graph import StateGraph, END

# Create a new LangGraph state graph
graph = StateGraph()

from codeideagenerator import CodeIdeaGenerator
graph.add_node("CodeIdeaGenerator", CodeIdeaGenerator)
from javacodesynthesizer import JavaCodeSynthesizer
graph.add_node("JavaCodeSynthesizer", JavaCodeSynthesizer)
from codequalityassessor import CodeQualityAssessor
graph.add_node("CodeQualityAssessor", CodeQualityAssessor)
from feedbackintegrator import FeedbackIntegrator
graph.add_node("FeedbackIntegrator", FeedbackIntegrator)
from javacodeexporter import JavaCodeExporter
graph.add_node("JavaCodeExporter", JavaCodeExporter)
graph.add_edge("CodeIdeaGenerator", "JavaCodeSynthesizer")
graph.add_edge("JavaCodeSynthesizer", "CodeQualityAssessor")
graph.add_edge("CodeQualityAssessor", "FeedbackIntegrator")
graph.add_edge("FeedbackIntegrator", "JavaCodeExporter")
graph.set_entry_point("CodeIdeaGenerator")
graph.add_edge("JavaCodeExporter", END)

if __name__ == '__main__':
    result = graph.run({'input': 'start'})
    print(result)