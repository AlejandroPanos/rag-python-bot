# LangChain Documentation Chat

Run the Streamlit chat from the project root:

```bash
uv run --env-file .env streamlit run app.py
```

The `.env` file must define `OPENAI_API_KEY` and `PINECONE_API_KEY`, and the
`langchain-docs` Pinecone index must be available. Chat history is kept in the
current Streamlit session and included when answering follow-up questions.