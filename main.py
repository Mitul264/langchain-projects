from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI

import os

from openai import OpenAI
load_dotenv()

def main():
    information = """
    is Holiness Mahant Swami Maharaj (Swami Keshavjivandasji) is the sixth and present spiritual guru of the BAPS Swaminarayan Sanstha. 
    HH Mahant Swami Maharaj was born to Dahiben and Manibhai Narayanbhai Patel on 13 September 1933 (Bhadarva vad 9, Samvat 1989) in Jabalpur, Madhya Pradesh, India. A few days later, Brahmaswarup Shastriji Maharaj, the founder of BAPS, visited Jabalpur, where he blessed the newborn child and named him Keshav. His family also lovingly called him Vinu. 
    Manibhai was originally a native of Anand in Gujarat and had settled in Jabalpur for business. Vinubhai spent his formative years in Jabalpur, completing his primary and secondary education in an English-medium school. He was exceptionally brilliant and completed his 12th grade at the Christ Church Boys' Senior Secondary School in Jabalpur. Thereafter, he returned with his parents to his native town of Anand, where he enrolled to study at the College of Agriculture. Despite his deep inner spirituality, his sharp intellect was inclined towards rational and logical reasoning. Only a great spiritual master could penetrate his reasoning and awaken the dormant spiritual spark within him. In 1951-52, he came into the contact of His Holiness Yogiji Maharaj, the spiritual successor of Brahmaswarup Shastriji Maharaj. Impressed by Yogiji Maharaj’s spiritual charisma and selfless love, he traveled with Yogiji Maharaj during his summer vacations. Yogiji Maharaj's love drew the young Vinubhai closer towards him.
    Vinubhai graduated with a bachelor’s degree in agriculture from Anand and through his association with Yogiji Maharaj he was inspired to take the path of renunciation. In 1957, Yogiji Maharaj gave him parshad diksha and renamed him Vinu Bhagat. Then, Yogiji Maharaj told him to accompany him in his vicharan to look after his daily correspondence and other services.
    """

    summary_template = f"""
    Given the information {information} about a person I want you to create:
    1. A short summary
    2. Two interesting facts about them
    """

    summary_prompt_template = PromptTemplate(input_variables=["information"], template=summary_template)
    llm_openAI = ChatOpenAI(temperature=0, model="gpt-4o-mini")
    llm_googleGenAI = ChatGoogleGenerativeAI(model="gemini-2.0-flash")
    chain = summary_prompt_template | llm_openAI

    response = chain.invoke(input={"information": information})

    print("Model Response:")
    print(response.text)


if __name__ == "__main__":
    main()
