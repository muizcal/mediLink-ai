from datetime import datetime
from uuid import uuid4
from uagents import Agent, Context, Protocol
from uagents.contrib.protocols.chat import (
    ChatAcknowledgement,
    ChatMessage,
    EndSessionContent,
    StartSessionContent,
    TextContent,
    chat_protocol_spec,
)

agent = Agent(name="PatientAgent")

chat_proto = Protocol(spec=chat_protocol_spec)

def create_text_chat(text: str, end_session: bool = False) -> ChatMessage:
    content = [TextContent(type="text", text=text)]
    return ChatMessage(
        timestamp=datetime.utcnow(),
        msg_id=uuid4(),
        content=content,
    )

@chat_proto.on_message(ChatMessage)
async def handle_message(ctx: Context, sender: str, msg: ChatMessage):
    ctx.logger.info(f"Message from {sender}: {msg}")
    for item in msg.content:
        if isinstance(item, TextContent):
            text = item.text.lower()
            if "fever" in text:
                response = "It sounds like you have a fever. Please stay hydrated. Do you also have headaches?"
            elif "headache" in text:
                response = "A headache can have many causes. Have you had enough rest or water today?"
            else:
                response = "Can you describe your symptoms in more detail?"
            reply = create_text_chat(response)
            await ctx.send(sender, reply)

agent.include(chat_proto, publish_manifest=True)

if __name__ == "__main__":
    agent.run()
