from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel,RunnablePassthrough, RunnableLambda


load_dotenv()

prompt =PromptTemplate(
    template="Genetare a joke about topic{topic}",
    input_variables =['topic']
)

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

parser = StrOutputParser()

def word_count(text):
    return len(text.split())

joke_gen_chian =RunnableSequence(prompt,model,parser)

parallel_chain=RunnableParallel({
    'joke':RunnablePassthrough(),
    'word_count': RunnableLambda(word_count)
})

final_chain = RunnableSequence(joke_gen_chian,parallel_chain)

result = final_chain.invoke({'topic':'AI'})

print(result['joke'])
print(result['word_count'])
