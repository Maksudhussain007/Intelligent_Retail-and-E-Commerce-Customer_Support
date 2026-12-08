"""Async execution wrapper with bounded retries and safe failure output."""
import asyncio
from src.orchestration.langgraph.graph_builder import build_graph

async def execute(state:dict,*,checkpointer=None,max_retries:int=1)->dict:
    if max_retries<0 or max_retries>3:raise ValueError("max_retries must be between 0 and 3")
    graph=build_graph(checkpointer=checkpointer)
    for attempt in range(max_retries+1):
        try:return await asyncio.wait_for(graph.ainvoke(state),timeout=120)
        except Exception as exc:
            if attempt==max_retries:
                return {**state,"answer":"The workflow could not complete safely. Please retry or request human review.","citations":[],"validation":{"valid":False,"reason":type(exc).__name__},"escalation_required":True,"retry_count":attempt}
            await asyncio.sleep(0.25*(2**attempt))
