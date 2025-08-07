from dotenv import load_dotenv
load_dotenv()
from langchain_core.prompts import PromptTemplate
from langchain.chat_models import init_chat_model
import sqlite3
model = init_chat_model("llama3-8b-8192", model_provider="groq")
def query_generator(question):
    prompt =PromptTemplate.from_template( 
    """
    #role
    You are an expert in sql query generation you will be provided with
    user question {question} and table schemas of sqlite database name :{database_name}

    #Schemas 
    CREATE TABLE IF NOT EXISTS teacher (
                    teacher_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    subject TEXT NOT NULL,
                    email TEXT UNIQUE,
                    hire_date TEXT
                )
    CREATE TABLE IF NOT EXISTS student (
                    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    age INTEGER,
                    grade INTEGER,
                    marks INTEGER,
                    teacher_id INTEGER,
                    FOREIGN KEY (teacher_id) REFERENCES teacher (teacher_id)
    )

    #Istruction
    - Queries query only on the provided schema
    - If the question is not related to the given schemas give output response as 'question not related to this topic'
    - don't included any explanation about query just give the query
    - Don't add  ``` in the response

    """)
    llm = prompt | model

    question = "i want student details whose marks is more than 70"

    response = llm.invoke({"question":question,"database_name":"school.db"})

    return response.content
def query_executer(generated_query):
    conn = sqlite3.connect('school.db')
    cursor = conn.cursor()
    
    cursor.execute(generated_query)
    database_response = cursor.fetchall()
    
    return database_response
def respose_to_user(executed_query):
    
   prompt = PromptTemplate.from_template(
    """
    #role
    you are a query output to natual language converter. you are provided with 
    a query output{executed_query} you have to convert that into user understandble language which is nlp
    
    #instructions
    * just give me a detail summary of output
    * include emoji's 
    """
   )
   llm = prompt | model
   final_response = llm.invoke({"executed_query":executed_query})
   
   return final_response 
   

if __name__ == "__main__":
    question = "i want student details whose marks is more than 70"
    generated_query = query_generator(question)
    executed_query = query_executer(generated_query)
    final_response = respose_to_user(executed_query)
    print(final_response.content)
    
    



