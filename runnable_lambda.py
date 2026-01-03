# from langchain_openai import ChatOpenAI
# from langchain_core.prompts import PromptTemplate
# from langchain_core.output_parsers import StrOutputParser
# from dotenv import load_dotenv
# from langchain.schema.runnable import RunnableSequence, RunnableLambda, RunnablePassthrough, RunnableParallel

# load_dotenv()

# def word_count(text):
#     return len(text.split())

# prompt = PromptTemplate(
#     template='Write a joke about {topic}',
#     input_variables=['topic']
# )

# model = ChatOpenAI()

# parser = StrOutputParser()

# joke_gen_chain = RunnableSequence(prompt, model, parser)

# parallel_chain = RunnableParallel({
#     'joke': RunnablePassthrough(),
#     'word_count': RunnableLambda(word_count)
# })

# final_chain = RunnableSequence(joke_gen_chain, parallel_chain)

# result = final_chain.invoke({'topic':'AI'})

# final_result = """{} \n word count - {}""".format(result['joke'], result['word_count'])

# print(final_result)



from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import (
    RunnableSequence,
    RunnableLambda,
    RunnablePassthrough,
    RunnableParallel
)
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

# Custom Python function
def word_count(text):
    return len(text.split())

prompt = PromptTemplate(
    template="Write a joke about {topic}",
    input_variables=["topic"]
)

# ✅ Gemini model
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite",
    temperature=0.7
)

parser = StrOutputParser()

# Step 1: Generate joke
joke_gen_chain = RunnableSequence(
    prompt,
    model,
    parser
)

# Step 2: Parallel execution
parallel_chain = RunnableParallel({
    "joke": RunnablePassthrough(),      # pass joke unchanged
    "word_count": RunnableLambda(word_count)  # apply Python function
})

# Step 3: Combine
final_chain = RunnableSequence(
    joke_gen_chain,
    parallel_chain
)

result = final_chain.invoke({"topic": "AI"})

final_result = f"""{result['joke']}
Word count - {result['word_count']}"""

print(final_result)
