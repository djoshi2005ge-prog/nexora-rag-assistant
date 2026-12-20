from langchain_community.document_loaders import DirectoryLoader,TextLoader,PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings,ChatGoogleGenerativeAI
from langchain_chroma import Chroma
from dotenv import load_dotenv 
# Loading Text Documents

load_dotenv()

chat_model = ChatGoogleGenerativeAI(
    model = 'gemini-2.5-flash'
)


txt_loader = DirectoryLoader(
    'Nexora_Company_Documents',
    glob='**/*.txt',
    loader_cls=TextLoader
)

txt_docs = txt_loader.load()

pdf_loader = DirectoryLoader(
    'Nexora_Company_Documents',
    glob='**/*.pdf',
    loader_cls=PyPDFLoader
)

pdf_docs = pdf_loader.load()


documents = txt_docs + pdf_docs

# print('Total Document pages/records loaded:',len(documents))

# for doc in documents:
#     print("metadata",doc.metadata)
#     print('page Content:',doc.page_content[0:200])
#     print('-'*50)


# Performing Text Splitting (Chunking)

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 800,
    chunk_overlap = 200
)

chunks = text_splitter.split_documents(documents)

# print(chunks[20].page_content)
# print('-'*55)
# print(chunks[21].page_content)


# for i,chunk in enumerate(chunks[:5]):
#     print(f'Chunk {i+1}')
#     print("Source:",chunk.metadata.get('source'))
#     print("Length:",len(chunk.page_content))
#     print("Content:",chunk.page_content)
#     print("-"*50)


embedding_model = GoogleGenerativeAIEmbeddings(
    model='gemini-embedding-2',
    output_dimensionality=768
)

sample_embedding = embedding_model.embed_query("how many annual leaves do Nexora employees get?")

all_embeddings = embedding_model.embed_documents(
    [chunk.page_content for chunk in chunks]
)

print("Total chunks:", len(chunks))
print("Total Embeddings:", len(all_embeddings))
print("Dimensions:",len(all_embeddings[0]))

vector_store = Chroma(
    collection_name='nexora_documents',
    embedding_function=embedding_model,
    persist_directory='./chroma_db'
)


# vector_store.reset_collection()

ids = []

for i,chunk in enumerate(chunks):
    ids.append(str(i))


vector_store.add_documents(
    documents=chunks,
    ids=ids
)

print("Total Collection:",vector_store._collection.count())



from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_template("""
You are Nexora's HR Assistant.
Answer the user's question using only the context provided below.
if the answer is not available in the context provided , say:
'I Could not find the relevant information.'
Context:
{context}

Question:
{question}
""")

generation_chain = prompt|chat_model

question = input("Ask Nexora Assistant: ")

retrieved_docs = vector_store.similarity_search(
    question,
    k=3
)

context = '\n\n'.join(
    doc.page_content for doc in retrieved_docs
)

response = generation_chain.invoke(
    {
        'context': context,
        'question': question
    }
)

print(response.text)