from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore

# STEP 0: DECLARE VARIABLES
load_dotenv()
FILE_PATH = "data.pdf"
EMBEDDING_MODEL = "text-embedding-3-small"
QDRANT_URL = "http://localhost:6333"
QDRANT_COLLECTION_NAME = "company_data"

# STEP 1: LOAD THE PDF INTO TEXT
loader = PyPDFLoader(
    file_path=FILE_PATH
)
pdf_text_data = loader.load()
print("PDF LOADED SUCCESSFULLY")

# STEP 2: CHUNKING STRATEGY
text_splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=0)
chunks = text_splitter.split_documents(pdf_text_data)
print("CHUNKING COMPLETED")

# STEP 3: EMBEDDING MODEL
embeddings = OpenAIEmbeddings(
    model=EMBEDDING_MODEL
)
print("EMBEDDING MODEL CHOSEN")

# STEP 4: SAVE CHUNKS TO VECTOR DATABASE
qdrant = QdrantVectorStore.from_documents(
    chunks,
    embeddings,
    url=QDRANT_URL,
    prefer_grpc=False,
    collection_name=QDRANT_COLLECTION_NAME,
)
print("CHUNKS SAVED TO VECTOR DB SUCCESSFULLY")