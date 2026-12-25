# GenAI Learning

My journey into Generative AI engineering, one working project at a time: from Python fundamentals to a Retrieval-Augmented Generation (RAG) app that answers questions from a PDF.

## Highlight: Ask your PDF

Upload a PDF and ask questions about it in a chat interface. The assistant is instructed to answer only from the document, and to say so when the answer is not there.

```
PDF → text chunks → embeddings → ChromaDB
Question → MMR retrieval (4 chunks) → prompt + Gemini → answer
```

- **Chunking:** 1000 characters with 200 overlap
- **Embeddings:** `all-MiniLM-L6-v2`, run locally
- **Retrieval:** Maximal Marginal Relevance, to get relevant but varied chunks
- **LLM:** Google Gemini
- **Separate storage per PDF:** each file gets its own collection, so documents never mix

## Projects

| Project | What it does | Skills |
|---|---|---|
| [01-TaskManagerCLI](./01-TaskManagerCLI) | Add, view, edit, delete and complete tasks in the terminal | Python, OOP, input validation |
| [02-JSON](./02-JSON) | Task manager that keeps tasks after restart | JSON, file handling, error handling |
| PDF Chatbot: [terminal](./03-pdf-chatbot) and [web app](./04-pdf-chatbot-UI) | Ask questions about a PDF; the web app lets you upload your own text-based PDF | LangChain, ChromaDB, RAG, Streamlit |

## Getting started

```bash
git clone https://github.com/pranaliningole/genai-learning.git
cd genai-learning
python -m venv .venv
.venv\Scripts\activate        # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

For the chatbots, create a `.env` file in the root folder:

```
GOOGLE_API_KEY=your_api_key_here
```

### Run the projects

```bash
python 01-TaskManagerCLI/TaskManager.py
python 02-JSON/TaskManageWithJSON.py
streamlit run 04-pdf-chatbot-UI/UI_main.py
```

For `03-pdf-chatbot`, first update the file paths in `create_database.py` and `main.py` to match your computer, and place your PDF in `03-pdf-chatbot/document/`. Then run:

```bash
python 03-pdf-chatbot/create_database.py
python 03-pdf-chatbot/main.py
```

## Limitations

- Scanned (image-only) PDFs are not supported.
- Each question is answered on its own; the model does not use earlier chat messages.

## Roadmap

- [x] Python basics and CLI projects
- [x] JSON and file handling
- [x] LLM APIs and prompt engineering
- [x] RAG chatbot over PDFs, with a web UI
- [ ] SQL
- [ ] FastAPI
- [ ] Structured outputs
- [ ] Agent with tool calling

## Connect

I'm a student looking for **GenAI internship opportunities**.

[LinkedIn](https://www.linkedin.com/in/pranali-n-ingole/) · [GitHub](https://github.com/pranaliningole)
