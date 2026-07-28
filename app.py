import os
import tempfile
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain


load_dotenv()


APP_TITLE = "Challenge Alura Agente - Santos Pegasus Soluciones"
DEFAULT_PDF = Path("documento_base.pdf")


st.set_page_config(page_title=APP_TITLE, page_icon="🤖", layout="wide")

st.markdown(
    """
    <style>
      .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1200px;
      }
      .hero {
        padding: 1.5rem 1.8rem;
        border-radius: 1.25rem;
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 55%, #0b1220 100%);
        color: white;
        margin-bottom: 1.25rem;
        box-shadow: 0 18px 45px rgba(15, 23, 42, 0.22);
      }
      .hero h1, .hero p {
        margin: 0;
      }
      .hero p {
        opacity: 0.9;
        margin-top: 0.4rem;
      }
      .card {
        border: 1px solid rgba(148, 163, 184, 0.22);
        border-radius: 1rem;
        padding: 1rem 1.1rem;
        background: rgba(248, 250, 252, 0.92);
      }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    f"""
    <div class="hero">
      <h1>🤖 {APP_TITLE}</h1>
      <p>Buscador inteligente sobre PDFs con RAG, Gemini, FAISS y Streamlit.</p>
    </div>
    """,
    unsafe_allow_html=True,
)


if "messages" not in st.session_state:
    st.session_state.messages = []


def get_api_key() -> str | None:
    sidebar_key = st.sidebar.text_input("GOOGLE_API_KEY", type="password")
    env_key = os.getenv("GOOGLE_API_KEY")
    return sidebar_key.strip() or (env_key.strip() if env_key else None)


def save_uploaded_pdf(uploaded_file) -> str:
    suffix = Path(uploaded_file.name).suffix or ".pdf"
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp_file:
        temp_file.write(uploaded_file.getbuffer())
        return temp_file.name


def load_pdf_path(uploaded_file) -> tuple[str | None, str]:
    if uploaded_file is not None:
        return save_uploaded_pdf(uploaded_file), uploaded_file.name
    if DEFAULT_PDF.exists():
        return str(DEFAULT_PDF), DEFAULT_PDF.name
    return None, "documento_base.pdf"


@st.cache_resource(show_spinner=False)
def build_vectorstore(pdf_path: str, api_key: str):
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n\n", "\n", " ", ""],
    )
    chunks = splitter.split_documents(documents)

    embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001", google_api_key=api_key
    )
    return FAISS.from_documents(chunks, embeddings)


def build_rag_chain(vectorstore, api_key: str):
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    llm = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite", google_api_key=api_key, temperature=0.1
    )

    system_prompt = (
        "Eres el asistente técnico oficial de Santos Pegasus Soluciones. "
        "Responde solo con información recuperada del contexto. "
        "Si la respuesta no aparece en el contexto, indica que no se encuentra disponible en la base oficial. "
        "Usa un tono formal, claro y conciso.\n\n"
        "Contexto oficial recuperado:\n{context}"
    )

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_prompt),
            ("human", "{input}"),
        ]
    )
    combine_docs_chain = create_stuff_documents_chain(llm, prompt)
    return create_retrieval_chain(retriever, combine_docs_chain)


with st.sidebar:
    st.header("Configuración")
    st.caption("Pega aquí tu GOOGLE_API_KEY de Google AI Studio. Si prefieres, también puedes usar un archivo .env en la raíz.")
    api_key = get_api_key()
    st.markdown("---")
    uploaded_pdf = st.file_uploader("Carga el PDF base de conocimiento", type=["pdf"])
    st.caption("Si no subes un archivo, la app buscará documento_base.pdf en la raíz del proyecto.")
    st.markdown("---")
    st.info("Challenge Alura Agente para ONE G10. La app responde solo con el contenido del documento.")


pdf_path, pdf_label = load_pdf_path(uploaded_pdf)

main_col, side_col = st.columns([2, 1], gap="large")

with main_col:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Consulta técnica")
    st.write("Pregunta en español natural sobre onboarding, backend, arquitectura o reglas internas.")

    if not api_key:
        st.warning("Ingresa una GOOGLE_API_KEY para habilitar el agente.")
    elif pdf_path is None:
        st.warning("Falta el archivo documento_base.pdf o una carga manual de PDF.")
    else:
        try:
            with st.spinner(f"Procesando {pdf_label} y construyendo el índice vectorial..."):
                vectorstore = build_vectorstore(pdf_path, api_key)
                rag_chain = build_rag_chain(vectorstore, api_key)

            st.success(f"Base de conocimiento lista: {pdf_label}")

            user_question = st.chat_input("Escribe tu pregunta técnica")
            if user_question:
                st.session_state.messages.append({"role": "user", "content": user_question})
                with st.spinner("Buscando en el documento y redactando respuesta..."):
                    result = rag_chain.invoke({"input": user_question})
                    answer = result["answer"]
                    sources = result.get("context", [])

                st.session_state.messages.append({"role": "assistant", "content": answer})

                for message in st.session_state.messages:
                    with st.chat_message(message["role"]):
                        st.markdown(message["content"])

                with st.expander("Ver fragmentos usados para responder"):
                    if sources:
                        for index, document in enumerate(sources, start=1):
                            page_number = document.metadata.get("page", 0) + 1
                            st.markdown(f"**Fragmento {index} - página {page_number}**")
                            st.write(document.page_content)
                    else:
                        st.write("No se recuperaron fragmentos para esta consulta.")
            elif st.session_state.messages:
                for message in st.session_state.messages:
                    with st.chat_message(message["role"]):
                        st.markdown(message["content"])
            else:
                st.info("Escribe una pregunta para iniciar la conversación.")
        except Exception as error:
            st.error(f"No se pudo procesar el documento o llamar a Gemini: {error}")
    st.markdown("</div>", unsafe_allow_html=True)

with side_col:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Requisitos cubiertos")
    st.write("- Documento PDF organizado")
    st.write("- Agente RAG en Python")
    st.write("- Evidencia de despliegue en OCI en el README")
    st.write("- Repositorio listo para GitHub")
    st.markdown("</div>", unsafe_allow_html=True)
