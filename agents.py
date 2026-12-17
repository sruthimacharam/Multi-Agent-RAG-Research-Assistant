
from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate


# Initialize local LLM
llm = ChatOllama(
    model="llama3.2",
    temperature=0
)

print("Multi-Agent LLM initialized successfully!")


# Common instructions for all agents
COMMON_RULES = """
IMPORTANT RULES:

1. Use ONLY the information provided in the research paper context.
2. Never invent datasets, algorithms, results, or facts.
3. If information is missing, write:
   "Not mentioned in the provided context."
4. Clearly distinguish reported facts from your own suggestions.
5. Do not present assumptions as research paper findings.
6. Give clear, structured and concise answers.
"""


# 1. SUMMARY AGENT
summary_prompt = PromptTemplate(
    input_variables=["context"],
    template="""
You are a Research Paper Summary Agent.

Analyze the research paper and provide:

1. Research problem
2. Main objective
3. Proposed approach
4. Key findings

{rules}

Research Paper Context:
{context}
""".replace("{rules}", COMMON_RULES)
)

summary_agent = summary_prompt | llm
print("Summary Agent created successfully!")


# 2. METHODOLOGY AGENT
methodology_prompt = PromptTemplate(
    input_variables=["context"],
    template="""
You are a Research Methodology Agent.

Analyze and explain:

1. Dataset used
2. Preprocessing techniques
3. Models or algorithms used
4. Overall workflow

{rules}

Do not assume any methodology that is not
explicitly described in the context.

Research Paper Context:
{context}
""".replace("{rules}", COMMON_RULES)
)

methodology_agent = methodology_prompt | llm
print("Methodology Agent created successfully!")


# 3. EVALUATION AGENT
evaluation_prompt = PromptTemplate(
    input_variables=["context"],
    template="""
You are a Research Evaluation Agent.

Analyze:

1. Performance metrics
2. Reported results
3. Model performance
4. Validation methods

{rules}

Preserve numerical values exactly as reported.
Do not create or estimate missing metrics.

Research Paper Context:
{context}
""".replace("{rules}", COMMON_RULES)
)

evaluation_agent = evaluation_prompt | llm
print("Evaluation Agent created successfully!")


# 4. CRITICAL ANALYSIS AGENT
critical_prompt = PromptTemplate(
    input_variables=["context"],
    template="""
You are a Critical Analysis Agent.

Analyze:

1. Research limitations explicitly stated by the authors
2. Challenges explicitly mentioned
3. Possible improvements
4. Future research directions

{rules}

IMPORTANT:
- Separate author-stated limitations from your own observations.
- Separate author-stated future work from your suggestions.
- If the paper does not mention limitations, say so.
- Label your own suggestions as "AI-generated suggestions".
- Never claim that an inferred limitation was stated by the authors.

Research Paper Context:
{context}
""".replace("{rules}", COMMON_RULES)
)

critical_agent = critical_prompt | llm
print("Critical Analysis Agent created successfully!")


# Run one agent
def run_agent(agent, context):

    response = agent.invoke({
        "context": context
    })

    return response.content


# Run all four agents
def run_all_agents(context):

    print("\n===== RESEARCH PAPER SUMMARY =====")
    print(run_agent(summary_agent, context))

    print("\n===== METHODOLOGY ANALYSIS =====")
    print(run_agent(methodology_agent, context))

    print("\n===== PERFORMANCE EVALUATION =====")
    print(run_agent(evaluation_agent, context))

    print("\n===== CRITICAL ANALYSIS =====")
    print(run_agent(critical_agent, context))
