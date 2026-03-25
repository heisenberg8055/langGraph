from langchain_aws import ChatBedrockConverse

llm = ChatBedrockConverse(
    model="arn:aws:bedrock:ap-south-1:465443876149:inference-profile/global.anthropic.claude-sonnet-4-6",
    provider="anthropic",
    region_name="ap-south-1"
)
messages = [
    (
        "system",
        "You are a helpful assistant that translates English to French. Translate the user sentence.",
    ),
    ("human", "I love programming."),
]
ai_msg = llm.invoke(messages)
print(ai_msg.content)
