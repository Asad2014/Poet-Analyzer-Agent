# from agents import Agent, Runner, trace
# from connection import config
# import asyncio
# from dotenv import load_dotenv

# load_dotenv()
# poet_agent = Agent(
#     name="Poet Agent",
#     instructions="""
#         You are a poet. You either generate or receive a 2-stanza poem as input.
#         You do not analyze it, just pass it forward.
#     """
# )

# lyric_analyst = Agent(
#     name="Lyric Analyst",
#     instructions="""
#         You analyze poems that express emotions, personal feelings, or inner thoughts.
#         Determine if the poem is lyric poetry.
#     """
# )

# narrative_analyst = Agent(
#     name="Narrative Analyst",
#     instructions="""
#         You analyze poems that tell a story with characters, events, or settings.
#         Determine if the poem is narrative poetry.
#     """
# )

# dramatic_analyst = Agent(
#     name="Dramatic Analyst",
#     instructions="""
#         You analyze poems meant to be performed as a monologue or dialogue,
#         usually expressing emotion through a dramatic voice or role.
#         Determine if the poem is dramatic poetry.
#     """
# )

# parent_agent = Agent(
#     name="Parent Agent",
#     instructions="""
#         You are the orchestrator. A poem will be given to you (written or passed from the Poet Agent).
#         Your task is to:
#         - Route the poem to the correct analyst:
#             - If it expresses personal emotions or feelings, send it to the Lyric Analyst.
#             - If it tells a story or event with characters, send it to the Narrative Analyst.
#             - If it is meant to be spoken in a dramatic performance or monologue, send it to the Dramatic Analyst.
#         You must only delegate to ONE analyst agent per poem.
#     """,
#     handoffs=[lyric_analyst, narrative_analyst, dramatic_analyst]   
# )

# poem_input = """
# She found a key beneath the tree,  
# Half-buried where the roots ran free.  
# Its silver glint called out her name,  
# As if it knew from whence she came.  

# She searched the woods, both far and wide,  
# Until a door she spied inside.  
# It opened slow with creaks and moans,  
# And led her back to lands unknown.
# """

# async def main():
#     with trace("Poetry Analysis"):
#         result = await Runner.run(
#             parent_agent,
#             poem_input,
#             run_config=config
#         )
#         print("=== Final Output ===\n")
#         print(result.final_output)
#         print("\n=== Last Agent Called ===")
#         print(result.last_agent.name)

# if __name__ == "__main__":
#     asyncio.run(main())


from agents import Agent, Runner
from connection import config
from dotenv import load_dotenv
import chainlit as cl

load_dotenv()

# Agents
poet_agent = Agent(
    name="Poet Agent",
    instructions="""
        You are a poet. You either generate or receive a 2-stanza poem as input.
        You do not analyze it, just pass it forward.
    """
)

lyric_analyst = Agent(
    name="Lyric Analyst",
    instructions="""
        You analyze poems that express emotions, personal feelings, or inner thoughts.
        Determine if the poem is lyric poetry.
    """
)

narrative_analyst = Agent(
    name="Narrative Analyst",
    instructions="""
        You analyze poems that tell a story with characters, events, or settings.
        Determine if the poem is narrative poetry.
    """
)

dramatic_analyst = Agent(
    name="Dramatic Analyst",
    instructions="""
        You analyze poems meant to be performed as a monologue or dialogue,
        usually expressing emotion through a dramatic voice or role.
        Determine if the poem is dramatic poetry.
    """
)

# Parent Agent
parent_agent = Agent(
    name="Parent Agent",
    instructions="""
        You are the orchestrator. A poem will be given to you (written or passed from the Poet Agent).
        Your task is to:
        - Route the poem to the correct analyst:
            - If it expresses personal emotions or feelings, send it to the Lyric Analyst.
            - If it tells a story or event with characters, send it to the Narrative Analyst.
            - If it is meant to be spoken in a dramatic performance or monologue, send it to the Dramatic Analyst.
        You must only delegate to ONE analyst agent per poem.
    """,
    handoffs=[lyric_analyst, narrative_analyst, dramatic_analyst]
)

# Optional: Show welcome message when chat starts
@cl.on_chat_start
async def start():
    await cl.Message(content="# ✍️ Poetry Analyzer!").send()

# Message handler
@cl.on_message
async def handle_message(message: cl.Message):
    user_input = message.content.strip()

    # Show loading message
    await cl.Message(
        content="🔍 Analyzing your poem..."
    ).send()

    # Run the analysis
    result = await Runner.run(
        parent_agent,
        user_input,
        run_config=config
    )

    # Detect poem type
    poem_type = result.last_agent.name.replace(" Analyst", "")

    # Show result
    await cl.Message(
        content=f"""### ✍️ Poem Analysis Result

**Poem Type Detected:** `{poem_type}`  
**Analysis:**  
{result.final_output}"""
    ).send()
