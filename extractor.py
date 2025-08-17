import fitz

from langchain.text_splitter import CharacterTextSplitter
from langchain_community.embeddings import CohereEmbeddings
from langchain_community.vectorstores import FAISS


path= 'Active_Engagement_with_Virtual_Reality_Reduces_Stress_and_Increases_Positive_Emotions.pdf'
doc = fitz.open(path)
for page in doc:
    text = page.get_text()
    
        
        #split into chunks
text_splitter = CharacterTextSplitter( separator="\n",
            chunk_size=1000,
            chunk_overlap=200,
            length_function = len
        )
chunks = text_splitter.split_text(text)

        #create embeddings
embeddings = CohereEmbeddings(model="embed-english-light-v3.0",
                cohere_api_key="ebKKy4AEuISBveaTJVII2L1qm38v6zX66GDlul3j")
knowledge_base = FAISS.from_texts(chunks, embeddings)