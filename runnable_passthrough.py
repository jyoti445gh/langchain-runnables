# from langchain_openai import ChatOpenAI
# from langchain_core.prompts import PromptTemplate
# from langchain_core.output_parsers import StrOutputParser
# from dotenv import load_dotenv
# from langchain.schema.runnable import RunnableSequence, RunnableParallel, RunnablePassthrough

# load_dotenv()

# prompt1 = PromptTemplate(
#     template='Write a joke about {topic}',
#     input_variables=['topic']
# )

# model = ChatOpenAI()

# parser = StrOutputParser()

# prompt2 = PromptTemplate(
#     template='Explain the following joke - {text}',
#     input_variables=['text']
# )

# joke_gen_chain = RunnableSequence(prompt1, model, parser)

# parallel_chain = RunnableParallel({
#     'joke': RunnablePassthrough(),
#     'explanation': RunnableSequence(prompt2, model, parser)
# })

# final_chain = RunnableSequence(joke_gen_chain, parallel_chain)

# print(final_chain.invoke({'topic':'cricket'}))


from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import (
    RunnableSequence,
    RunnableParallel,
    RunnablePassthrough
)
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

# Prompt 1: Joke
prompt1 = PromptTemplate(
    template="Write a joke about {topic}",
    input_variables=["topic"]
)

# Prompt 2: Explanation
prompt2 = PromptTemplate(
    template="Explain the following joke: {text}",
    input_variables=["text"]
)

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite",
    temperature=0.7
)

parser = StrOutputParser()

# Step 1: Generate joke
joke_gen_chain = RunnableSequence(
    prompt1,
    model,
    parser
)

# Step 2: Run in parallel
parallel_chain = RunnableParallel({
    "joke": RunnablePassthrough(),  # pass joke as-is
    "explanation": RunnableSequence(
        prompt2,
        model,
        parser
    )
})

# Step 3: Combine
final_chain = RunnableSequence(
    joke_gen_chain,
    parallel_chain
)

print(final_chain.invoke({"topic": "cricket"}))
