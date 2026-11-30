from langchain_community.document_loaders import DirectoryLoader,TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

# ------------------------------------- - ------------------------------------ #

print('starting')

loader=DirectoryLoader(
    path='documents/',
    glob = '*.md',
    loader_cls = TextLoader,
    loader_kwargs = {'encoding':'utf-8'}
)

docs=loader.load()
print('Document loaded succesfully')

# ------------------------------------- - ------------------------------------ #

print('Splitting documents')

splitter = RecursiveCharacterTextSplitter(
    chunk_size = 500,
    chunk_overlap = 100,
    separators = ['\n\n','\n',' ','']
)

chunks = splitter.split_documents(docs)

print('Chunking Succesfull')

# ------------------------------------- - ------------------------------------ #

print('Initializing embeddings')

embeddings= HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')

print('Embeddings initialized')

# ------------------------------------- - ------------------------------------ #

vectorstore=Chroma.from_documents(
    documents = chunks,
    embedding = embeddings,
    persist_directory = './chroma',
    collection_name = 'rag_telecom'
)

print('Vector store initialized.\nIngestion Complete')

# ------------------------------------- x ------------------------------------ #

