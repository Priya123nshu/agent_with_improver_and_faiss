# import json
# from typing import Dict, Any, Optional, List

# class DynamicPromptNode:
#     """
#     Dynamic Prompt Node (Memory-Driven Context Builder)
#     ---------------------------------------------------
#     - Merges user query with retrieved contextual memory from RAGManager.
#     - Generates a rich, schema-aligned enhanced prompt for ReaderAgent.
#     - Embeds corrective insights, system preferences, and design constraints.
#     """

#     def __init__(self, rag_manager):
#         self.rag = rag_manager

#     def generate_prompt(self, user_query: str, k: int = 3) -> str:
#         """
#         Build a context-aware, schema-compatible planning prompt for ReaderAgent.
#         """
#         contexts = self.rag.fetch_context(user_query, k=k)

#         # Fallback prompt when no relevant context is found
#         if not contexts:
#             return f"""
# [User Objective]
# {user_query}

# [Instruction]
# Design a complete multi-agent architecture using your choice of framework (LangGraph, CrewAI, or AutoGen).
# Produce a validated JSON plan adhering to the following structure:
#   - "framework": string
#   - "language": string
#   - "llm": string
#   - "embedding_model": string
#   - "components": array or object, each with name, description, inputs, outputs, dependencies
#   - "termination_policy": object (rules, max_steps, etc.)
#   - "files": optional list of source files

# Rules:
# 1. Avoid generic agent names (ReaderAgent, WriterAgent, etc.).
# 2. Invent meaningful, domain-specific component names.
# 3. Ensure architectural logic is modular, with data flow between components.
# 4. Output must be strictly valid JSON.
# """.strip()

#         # Process retrieved contextual memory blocks
#         context_blocks = []
#         for i, ctx in enumerate(contexts, 1):
#             try:
#                 data = json.loads(ctx["text"])
#                 sys = data.get("system_context", {})
#                 beh = data.get("behavioral_insights", {})
#                 corr = data.get("corrective_knowledge", {})
#                 val = data.get("validation_summary", {})

#                 block = f"""
# [Memory Block {i}]
# System Context:
#   - Preferred Framework: {sys.get('preferred_framework', 'N/A')}
#   - Preferred Language: {sys.get('preferred_language', 'N/A')}
#   - Preferred LLM: {sys.get('preferred_llm', 'N/A')}
#   - Embedding Model: {sys.get('preferred_embedding_model', 'N/A')}
#   - Active Tools: {sys.get('active_tools', 'N/A')}

# Behavioral Insights:
#   - Design Style: {beh.get('design_style', 'N/A')}
#   - Framework Usage Pattern: {beh.get('framework_preference', 'N/A')}
#   - Common Design Issues: {beh.get('common_errors', 'N/A')}
#   - Fix Patterns: {beh.get('fix_patterns', 'N/A')}

# Corrective Knowledge:
#   - Insight Summary: {corr.get('insight_summary', 'N/A')}
#   - Recommendations: {corr.get('recommendations', 'N/A')}
#   - Relevant Tags: {corr.get('relevance_tags', 'N/A')}

# Validation Summary:
#   - Schema Compliance Rate: {val.get('schema_compliance', 'N/A')}
#   - Plan Acceptance Rate: {val.get('plan_acceptance', 'N/A')}
#   - Frequent Validation Failures: {val.get('recurrent_issues', 'N/A')}
# """
#                 context_blocks.append(block.strip())
#             except Exception:
#                 context_blocks.append(f"[Unparsed Memory Block] {ctx['text'][:500]}")

#         merged_context = "\n\n".join(context_blocks)

#         # Build final prompt aligned with ReaderAgent’s schema and creative rules
#         return f"""
# [Dynamic Context Retrieved from Corrective Memory]
# {merged_context}

# [User Objective]
# {user_query}

# [Instruction]
# You are the **Reader Agent**, the autonomous planner.
# Using the above context, design a full agent-based system architecture that the WriterAgent can code.

# Follow these steps:
# 1. Select framework (LangGraph, CrewAI, or AutoGen) based on relevance from memory.
# 2. Choose programming language (Python or JavaScript) aligned with user’s previous preferences.
# 3. Define "components" as modular, domain-specific entities — each with name, description, inputs, outputs, and dependencies.
# 4. Include a "termination_policy" describing max steps or ending rules.
# 5. Optionally include "files" if necessary for modular code generation.
# 6. Ensure plan follows this JSON schema:

# {{
#   "framework": "string",
#   "language": "string",
#   "llm": "string",
#   "embedding_model": "string",
#   "components": "object or array",
#   "termination_policy": "object",
#   "files": "array or null"
# }}

# Rules:
# - Avoid generic names like ReaderAgent, WriterAgent, ValidatorAgent, ImproverAgent, CoordinatorAgent.
# - Produce clear, creative, context-aware designs aligned with the retrieved memory.
# - The output must be **strictly valid JSON** (no markdown, no explanations).

# Return only the JSON object below.
# """.strip()



import json
from typing import Dict, Any


class DynamicPromptNode:
    """
    Dynamic Prompt Node
    - Retrieves memory blocks
    - Retrieves ALL user feedback from history
    - Generates improved ReaderAgent planning prompt
    """

    def __init__(self, rag_manager):
        self.rag = rag_manager

    def generate_prompt(self, user_query: str, k: int = 3) -> str:
        """Builds a memory-aware, feedback-aware system planning prompt."""

        # Retrieve similar memory blocks
        contexts = self.rag.fetch_context(user_query, k=k)

        # Retrieve ALL feedback across entire memory
        all_feedback = self.rag.get_all_feedback()
        feedback_section = (
            "\n".join([f"- {fb}" for fb in all_feedback])
            if all_feedback else "No user feedback stored yet."
        )

        # If no memory, return fallback
        if not contexts:
            return f"""
[Global User Feedback History]
{feedback_section}

[User Objective]
{user_query}

[Instruction]
Design a complete multi-agent architecture using LangGraph / CrewAI / AutoGen.

Follow schema:
{{
  "framework": "string",
  "language": "string",
  "llm": "string",
  "embedding_model": "string",
  "components": "object or array",
  "termination_policy": "object",
  "files": "array"
}}

Rules:
- Avoid generic names.
- Output valid JSON only.
""".strip()

        # Build detailed memory context
        context_blocks = []
        for i, ctx in enumerate(contexts, 1):
            try:
                data = json.loads(ctx["text"])
                sys = data.get("system_context", {})
                beh = data.get("behavioral_insights", {})
                corr = data.get("corrective_knowledge", {})
                val = data.get("validation_summary", {})

                block = f"""
[Memory Block {i}]
System Context:
  - Preferred LLM: {sys.get('preferred_llm')}
  - Embedding Model: {sys.get('preferred_embedding_model')}
  - Framework: {sys.get('framework')}
  - Active Tools: {sys.get('active_tools')}

Behavioral Insights:
  - Style: {beh.get('user_style_preference')}
  - Code Preferences: {beh.get('code_framework_preference')}
  - Common Errors: {beh.get('common_errors')}
  - Fix Patterns: {beh.get('fix_patterns')}
  - User Feedback: {beh.get('user_feedback')}

Corrective Knowledge:
  - Insight Summary: {corr.get('insight_summary')}
  - Recommendations: {corr.get('recommendations')}
  - Relevant Tags: {corr.get('relevance_tags')}
"""
                context_blocks.append(block.strip())
            except:
                context_blocks.append(f"[Unparsed Memory Block] {ctx['text'][:500]}")

        merged_context = "\n\n".join(context_blocks)

        # Final merged prompt
        return f"""
[Dynamic Context Retrieved from Corrective Memory]
{merged_context}

[Global User Feedback History]
{feedback_section}

[User Objective]
{user_query}

[Instruction]
Using the above context + user feedback history,
design a full agent-based architecture plan.

Output strictly valid JSON:
{{
  "framework": "string",
  "language": "string",
  "llm": "string",
  "embedding_model": "string",
  "components": "object or array",
  "termination_policy": "object",
  "files": "array"
}}

Rules:
- No markdown.
- No explanations.
- Only JSON.
""".strip()
