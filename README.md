# AI Medical Chatbot Using RAG

## Project Overview

An AI-powered educational medical chatbot developed using Retrieval-Augmented Generation (RAG). The application retrieves relevant information from medical PDF documents and generates contextual answers using a Large Language Model.

## Features

- Medical PDF document processing
- Text splitting and chunking
- Semantic search using embeddings
- FAISS vector storage and retrieval
- AI-generated contextual responses
- Retrieved sources with page numbers
- Interactive Streamlit web interface
- Basic error handling
- Secure API key configuration
- Medical safety instructions

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Programming language |
| Streamlit | Web interface |
| LangChain | RAG orchestration |
| Hugging Face | Embedding model |
| FAISS | Vector storage and similarity search |
| Groq | LLM inference |
| PyPDF | PDF text extraction |
| Python-dotenv | Environment variables |

## System Architecture

Medical PDF → PDF Loader → Text Splitting → Embeddings → FAISS Vector Store

User Question → Similarity Search → Retrieved Context → Groq LLM → Generated Answer → Streamlit UI

## Installation

1. Create and activate a Python virtual environment.
2. Install dependencies using `python -m pip install -r requirements.txt`.
3. Create a `.env` file containing `GROQ_API_KEY=your_api_key`.
4. Place the medical PDF in the `data` folder, matching the filename configured in `pdf_loader.py`.
5. Run `python pdf_loader.py` to generate the FAISS index and test retrieval.
6. Run `python -m streamlit run app.py`.
7. Open http://localhost:8501 in a browser.

## Knowledge Source

4 Steps to Manage Your Diabetes for Life — National Institute of Diabetes and Digestive and Kidney Diseases (NIDDK).

## Limitations

- Currently uses a single medical PDF.
- Answers depend on retrieved document content.
- AI-generated responses may contain inaccuracies.
- Requires internet access for Groq API communication.
- Not clinically validated.

## Future Enhancements

- Support multiple medical documents
- Conversation history
- PDF upload functionality
- Improved user interface
- Retrieval accuracy evaluation
- Cloud deployment

## Medical Disclaimer

This project is intended for educational purposes only. It does not provide medical diagnosis, prescriptions or professional medical advice. Users should consult qualified healthcare professionals for personal medical concerns.