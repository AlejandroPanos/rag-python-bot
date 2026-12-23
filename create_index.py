import os

from dotenv import load_dotenv
from pinecone import Pinecone, ServerlessSpec

load_dotenv()

if __name__ == "__main__":
    # Create the Pinecone client from the API key loaded from the project .env.
    pc = Pinecone(api_key=os.environ["PINECONE_API_KEY"])
    index_name = "langchain-docs"

    # Avoid a duplicate-index error when this setup script is run more than once.
    if pc.has_index(index_name):
        print(f"Index '{index_name}' already exists")
    else:
        pc.create_index(
            name=index_name,
            # Keep the dimension in sync with the embedding model used at ingestion.
            dimension=1536,
            # Use cosine similarity to compare document and query embeddings.
            metric="cosine",
            # Provision a serverless index in the AWS region used by this project.
            spec=ServerlessSpec(cloud="aws", region="us-east-1"),
        )
        print(f"Index '{index_name}' created")
