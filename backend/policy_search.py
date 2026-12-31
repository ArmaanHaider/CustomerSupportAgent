#Convert policy doxuments into embeddings using ChromaDB.

import os
import chromadb
from openai import OpenAI
from dotenv import load_dotenv
from pathlib import Path #Used to represent file paths

load_dotenv()

client = OpenAI()
EMBEDDING_MODEL=os.getenv("EMBEDDING_MODEL","text-embedding-3-small") #Uses embedding model in env, if not initialised uses the default one. The model has 1536 dimensions for embedding. 
                                                                      # Used for high volume RAG.

#Project directories
Base_dir = Path(__file__).reslove().parent #Sets Base_dir to absolute path of directory containing script.
Policy_dir = Base_dir/"data"/"policies"
Chroma_dir = Base_dir/"chroma_db"

#Initialising ChromaDB
chroma_client = chromadb.PersistentClient(path=str(Chroma_dir)) #Creates a client instance which tells ChromaDB where to store database files.

#Initialise Vector Collection
collection = chroma_client.get_or_create_collection(name="noteboom_policies", metadata={"hnsw:space":"cosine"})
#HNSW handles nearest neighbour searches and compares vectors using the space between vectors using a cosine function.
#Cosine distance = 1-A.B/|A||B|. Generally used for text embeddings. 

#Splitting documents into chunks
def split_text(text,chunk_size = 1000, overlap=200): #Initialises the chunk size the overlap.
    chunks=[]
    start=0
    while start<len(text):
        end=start+chunk_size
        chunks.append(text[start:end])
        start+=chunk_size-overlap
    return chunks



