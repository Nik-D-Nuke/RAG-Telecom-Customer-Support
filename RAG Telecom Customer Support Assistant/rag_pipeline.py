from typing import TypedDict,Annotated,Sequence
from langgraph.graph import StateGraph,START,END
from langchain_core.messages import BaseMessage,HumanMessage,SystemMessage
from langgraph.graph.message import add_messages

from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from dotenv import load_dotenv
load_dotenv()

import sqlite3
from langgraph.checkpoint.sqlite import SqliteSaver

import os
from tavily import TavilyClient
tavily=TavilyClient(api_key = os.getenv('TAVILY_API_KEY'))

# ------------------------------------- - ------------------------------------ #

class AgentState(TypedDict):
    messages:Annotated[Sequence[BaseMessage],add_messages]
    query:str
    context:str
    relevance:bool
    searched:bool

# ------------------------------------- - ------------------------------------ #

embeddings = HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')

vectorstore = Chroma(
    embedding_function = embeddings,
    persist_directory = './chroma',
    collection_name = 'rag_telecom'
)

retriever = vectorstore.as_retriever(
    search_type = 'similarity',
    search_kwargs = {'k':5}
)

def retriever_function(state:AgentState)->AgentState:
    """for retrieving context"""
    
    contexts = retriever.invoke(state['query'])
    
    format_context = '\n\n'.join(f'{context.metadata}\n{context.page_content},'
                                 for context in contexts )
    
    return {"context":format_context}

# ------------------------------------- - ------------------------------------ #

llm  = ChatGroq(model = 'openai/gpt-oss-120b',temperature = 0)

def generator(state:AgentState)->AgentState:
    """generating answer using llm with fetched context"""
    
    prompt_text =prompt_text = f"""You are a friendly, domain-specific assistant.

            Instructions:
            1. Respond naturally to greetings and casual conversation.
            2. For domain-related questions, use the retrieved context as your primary source.
            3. Do not invent facts that aren't supported by the context.
            4. If the answer isn't available in the context, clearly state exactly:
            'Retrieved context not relevant'
            5. Provide concise, conversational answers.
            6. Cite relevant sources where possible.
            
            When using web search results:
            1. Base your answer only on the provided search results.
            2. Do not invent announcements, dates, statistics or sources.
            3. Include source URLs from the search results.
            4. If the search results are insufficient, acknowledge it.

            Context:
            {state['context']}
            """
         
    system_prompt = SystemMessage(content=prompt_text)
    query = HumanMessage(content=state['query'])
    
    prompt = [system_prompt,*state['messages'],query]
    
    response = llm.invoke(prompt)
    
    if 'Retrieved context not relevant' in response.content:
        is_relevant = False
        messages = []
    else:
        is_relevant = True
        messages = [query,response]
    
    return {'messages':messages,'relevance':is_relevant}

# ------------------------------------- - ------------------------------------ #

def tavily_search(state:AgentState)->AgentState:
    """Web search if context is deemed irrelevant"""
    
    search = tavily.search(
        query = state['query'],
        search_depth = 'basic',
        max_results = 5
    )
    
    format_response = '\n\n'.join(f"\n{res['title']}\n{res['content']}\n{res['url']}"
                                  for res in search['results'])
    
    return {'context':format_response,'searched':True}

# ------------------------------------- - ------------------------------------ #

def router(state:AgentState)->str:
    """for decision making based on condition(routing)"""
    
    if state['searched'] == False  and  state['relevance'] == False:
        return 'search'
    else:
        return 'exit'
        
# ------------------------------------- - ------------------------------------ #

graph = StateGraph(AgentState)

graph.add_node('retriever',retriever_function)
graph.add_node('llm',generator)
graph.add_node('web_search',tavily_search)

graph.add_edge(START,'retriever')
graph.add_edge('retriever','llm')
graph.add_conditional_edges(
    'llm',
    router,
    {
        'search':'web_search',
        'exit': END
    }
)
graph.add_edge('web_search','llm')

conn = sqlite3.connect('checkpoint.db',check_same_thread = False )
checkpointer = SqliteSaver(conn)
agent = graph.compile(checkpointer = checkpointer) 

# ------------------------------------- - ------------------------------------ #