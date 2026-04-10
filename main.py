from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate , MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import SystemMessage , HumanMessage , AIMessage


chat = ChatOllama(
    model = "qwen2.5-coder:3b",
    temperature=0.7
)

chat_list = []


prompt = ChatPromptTemplate.from_messages(
    [("system", "You are expert in {topic}."),
     MessagesPlaceholder(variable_name="chat_history"),
     ("human", "{question}")]
)

chain = prompt | chat | StrOutputParser()

# resopone = chain.invoke({
#     "topic": "python Programming",
#     "question": "What is python?"
# })


# for chunk in chain.stream({
#     "topic": "JavaScript Programming",
#     "question": "Method to iterate over an array in javaciript?"
# }):
#     print(chunk, end="", flush=True)

max_turn = 10


def chat(question):

    if len(chat_list)/2 >= max_turn:
        return ("Sorry, I have reached the maximum number of turns. Please start a new conversation.")
    response = chain.invoke({
        "topic": "python Programming",
        "question": question,
        "chat_history": chat_list
    })

    chat_list.append(HumanMessage(content=question))
    chat_list.append(AIMessage(content=response))
    remmaing_turn = max_turn - len(chat_list)/2
    if remmaing_turn <= 2:
        response += f"\n\nNote: You have {remmaing_turn} turns left. Please consider starting a new conversation soon."

    return response 



def main():
    print("Chatbot is running. Type 'exit' to quit. or 'clear' to clear the chat history.")
    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break
        elif user_input.lower() == "clear":
            chat_list.clear()
            print("Chat history cleared.")
            continue
        else:
            response = chat(user_input)
            print(f"Chatbot: {response}")
        

main()
# print(chat("what is python?"))
# print(chat("tell me about my pervous question?"))

