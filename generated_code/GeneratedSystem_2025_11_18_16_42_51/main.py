# Auto-generated LangGraph Orchestrator
from langgraph.graph import StateGraph, END

# Create a new LangGraph state graph
graph = StateGraph()

from codeconceptextractor import CodeConceptExtractor
graph.add_node("CodeConceptExtractor", CodeConceptExtractor)
from javacodegenerator import JavaCodeGenerator
graph.add_node("JavaCodeGenerator", JavaCodeGenerator)
from commentaryenhancer import CommentaryEnhancer
graph.add_node("CommentaryEnhancer", CommentaryEnhancer)
from codevalidator import CodeValidator
graph.add_node("CodeValidator", CodeValidator)
from outputformatter import OutputFormatter
graph.add_node("OutputFormatter", OutputFormatter)
graph.add_edge("CodeConceptExtractor", "JavaCodeGenerator")
graph.add_edge("JavaCodeGenerator", "CommentaryEnhancer")
graph.add_edge("CommentaryEnhancer", "CodeValidator")
graph.add_edge("CodeValidator", "OutputFormatter")
graph.set_entry_point("CodeConceptExtractor")
graph.add_edge("OutputFormatter", END)

if __name__ == '__main__':
    result = graph.run({'input': 'start'})
    print(result)