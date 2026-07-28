# ⚙️ Challenge Alura Agente - Santos Pegasus Soluciones
### Sistema de Inteligencia Artificial RAG para Gestión de Documentación Técnica Back-end

[![Oracle Cloud](https://img.shields.io/badge/Oracle_Cloud-OCI_Compute-red?style=for-the-badge&logo=oracle)](https://cloud.oracle.com/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)](https://www.python.org/)
[![LangChain](https://img.shields.io/badge/LangChain-Orchestration-green?style=for-the-badge)](https://www.langchain.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-UI_Framework-FF4B4B?style=for-the-badge&logo=streamlit)](https://streamlit.io/)
[![Google Gemini](https://img.shields.io/badge/Google_Gemini-3.1_Flash_Lite-purple?style=for-the-badge&logo=googlegemini)](https://aistudio.google.com/)

Este repositorio contiene la solución oficial al **Challenge Alura Agente**, correspondiente a la fase final del programa **ONE (Oracle Next Education) - Cohorte G10 (Ruta Tech AI Builder)**.

---

## 📋 Tabla de Contenidos
1. [Contexto de Negocio](#-contexto-de-negocio)
2. [Funcionalidades del Agente](#-funcionalidades-del-agente)
3. [Arquitectura del Sistema (RAG Pipeline)](#-arquitectura-del-sistema-rag-pipeline)
4. [Estructura del Proyecto](#-estructura-del-proyecto)
5. [Stack Tecnológico](#-stack-tecnológico)
6. [Guía de Instalación y Ejecución Local](#-guía-de-instalación-y-ejecución-local)
7. [Casos de Uso y Ejemplos de Respuestas](#-casos-de-uso-y-ejemplos-de-respuestas)
8. [Despliegue en Oracle Cloud Infrastructure (OCI)](#-despliegue-en-oracle-cloud-infrastructure-oci)
9. [Buenas Prácticas de Seguridad](#-buenas-prácticas-de-seguridad)
10. [Créditos y Licencia](#-créditos-y-licencia)

---

## 🏢 Contexto de Negocio

**Santos Pegasus Soluciones** es una firma de tecnología especializada en el desarrollo de software altamente escalable bajo arquitectura de microservicios e integración de soluciones de Inteligencia Artificial Generativa. 

### El Problema
A medida que la ingeniería de desarrollo se expande, los nuevos ingenieros y desarrolladores pierden tiempo crítico navegando manualmente por voluminosos manuales de onboarding, guías de arquitectura back-end y protocolos de respuesta a incidentes en formato PDF.

### La Solución
Se construyó un **Agente de IA basado en RAG (Retrieval-Augmented Generation)**. Este sistema actúa como un asistente técnico centralizado que permite a los miembros del equipo realizar consultas en lenguaje natural en español, recibiendo respuestas inmediatas, sintetizadas y con trazabilidad a la fuente oficial del documento, eliminando el riesgo de alucinaciones.

---

## ✨ Funcionalidades del Agente

- **Ingesta Dinámica y Multafuente:** Carga por defecto del documento técnico oficial `documento_base.pdf` con opción de cargar PDFs adicionales mediante la interfaz.
- **Indexación Vectorial de Alta Velocidad:** Procesamiento semántico de fragmentos mediante **FAISS** y modelos de Embeddings de Google.
- **Respuestas Libres de Alucinaciones:** Prompting estricto orientado a dominio que exige al modelo responder únicamente si la información existe dentro del contexto recuperado.
- **Trazabilidad y Auditoría:** Mapeo de fragmentos consultados exponiendo la página exacta y extracto del documento de soporte.
- **Interfaz Conversacional Moderna:** UI construida sobre Streamlit con soporte para historial de mensajes (`st.session_state`), estilos personalizados en CSS y selector de credenciales en tiempo de ejecución.

---

## 🏗️ Arquitectura del Sistema (RAG Pipeline)

El flujo de datos sigue el estándar de orquestación RAG extremo a extremo:

```
┌─────────────────────────┐
│ documento_base.pdf      │ ── (Guía Oficial de Ingeniería Back-end)
└────────────┬────────────┘
             │
             ▼ [PyPDFLoader]
┌─────────────────────────┐
│ Carga y Extracción      │
└────────────┬────────────┘
             │
             ▼ [RecursiveCharacterTextSplitter: chunk_size=1000, overlap=200]
┌─────────────────────────┐
│ Fragmentación (Chunks)  │
└────────────┬────────────┘
             │
             ▼ [GoogleGenerativeAIEmbeddings: models/gemini-embedding-001]
┌─────────────────────────┐
│ Vectorización Semántica │
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐     Búsqueda k=3     ┌────────────────────────┐
│ VectorStore (FAISS)     │ ◄─────────────────── │ Consulta del Usuario   │
└────────────┬────────────┘                      │ (Streamlit UI)         │
             │                                   └───────────┬────────────┘
             │ Contexto Relevante                            │
             └──────────────────────┬────────────────────────┘
                                    │
                                    ▼ [Prompt Template Estricto]
                         ┌─────────────────────┐
                         │ Gemini 3.1 Flash    │ (LLM Model)
                         └──────────┬──────────┘
                                    │
                                    ▼
                         ┌─────────────────────┐
                         │ Respuesta Sintetizada│ ──> [Presentación al Usuario + Fuentes]
                         └─────────────────────┘
```

---

## 📂 Estructura del Proyecto

```
alura-agente-rag/
├── .env                       # Variables de entorno (Ignorado en Git)
├── .env.example               # Plantilla de variables de entorno públicas
├── .gitignore                 # Exclusión de archivos sensibles y entornos virtuales
├── app.py                     # Código fuente principal de la aplicación Streamlit y LangChain
├── documento_base.pdf         # Base de conocimiento oficial (PDF de Santos Pegasus Soluciones)
├── evidencia_app.png          # Captura de pantalla de prueba de ejecución en OCI
├── README.md                  # Documentación técnica completa del repositorio
└── requirements.txt           # Definición de dependencias y versiones de librerías
```

---

## 🛠️ Stack Tecnológico

| Categoría | Tecnología / Librería | Función en el Proyecto |
| :--- | :--- | :--- |
| **Lenguaje** | Python 3.10+ | Lenguaje base del proyecto |
| **Framework Web** | Streamlit 1.32+ | Interfaz de usuario interactiva y responsiva |
| **Orquestación IA** | LangChain / LangChain Classic | Pipeline de RAG, Prompting y Cadenas de Recuperación |
| **Modelo LLM** | Google Gemini 3.1 Flash Lite | Generación de lenguaje natural y síntesis de respuestas |
| **Embeddings** | Gemini Embeddings (`models/gemini-embedding-001`) | Vectorización semántica del contenido en texto |
| **Vector DB** | FAISS (Facebook AI Similarity Search) | Base de datos vectorial en memoria para búsquedas k-NN |
| **Procesamiento PDF** | PyPDF (`PyPDFLoader`) | Carga y extracción de texto estructurado desde archivos PDF |
| **Infraestructura** | Oracle Cloud Infrastructure (OCI Compute) | Despliegue en la nube sobre servidor Linux Ubuntu 22.04 LTS |

---

## 🚀 Guía de Instalación y Ejecución Local

### Prerrequisitos
- Python 3.10 o superior instalado.
- Una **API Key de Google Gemini** obtenida gratuitamente en [Google AI Studio](https://aistudio.google.com/).

### Pasos de Configuración:

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/Briansalazarh/alura-agente-rag.git
   cd alura-agente-rag
   ```

2. **Crear y activar un entorno virtual:**
   - En Linux/macOS:
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```
   - En Windows (PowerShell):
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```

3. **Instalar dependencias exigidas:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurar la API Key de Gemini:**
   Crea un archivo llamado `.env` en la raíz del proyecto basándote en `.env.example`:
   ```env
   GOOGLE_API_KEY=tu_api_key_real_de_google_ai_studio
   ```
   *(Nota: También es posible ingresar la API Key directamente en el campo de entrada de la barra lateral al ejecutar la app).*

5. **Iniciar el servidor local de Streamlit:**
   ```bash
   streamlit run app.py
   ```
   La aplicación estará disponible automáticamente en tu navegador web en `http://localhost:8501`.

---

## 💬 Casos de Uso y Ejemplos de Respuestas

A continuación se presentan ejemplos reales de interacción con el agente entrenado sobre la *Guía Oficial de Ingeniería Back-end (v2.4.0)* de **Santos Pegasus Soluciones**:

### Ejemplo 1: Consulta sobre Estándares Back-end
> **Usuario:** `¿Cuáles son los estándares para el desarrollo back-end?`  
> **Agente:** *"Los estándares para el desarrollo back-end en Santos Pegasus Soluciones, según la Guía de Ingeniería (versión 2.4.0), son los siguientes:*  
> *- **Gestión de Excepciones:** Se debe utilizar `@RestControllerAdvice`. Las excepciones de negocio deben ser personalizadas (`ResourceNotFoundException`, `BusinessRuleException`) y retornar errores bajo la especificación RFC 7807.*  
> *- **Documentación de APIs:** Es obligatorio el uso de la especificación OpenAPI (Swagger) generada automáticamente desde código.*  
> *- **Comunicación Síncrona:** Se estandariza el uso de `WebClient` (Spring WebFlux) para llamadas REST. El uso de `RestTemplate` está descontinuado para nuevos proyectos.*  
> *- **Patrones de Diseño:** Se fomenta el uso de patrones de diseño GoF para garantizar una base de código flexible."*

---

### Ejemplo 2: Consulta sobre Infraestructura Nube
> **Usuario:** `¿Cómo se gestiona la infraestructura cloud y dónde se despliega?`  
> **Agente:** *"Toda la infraestructura de Santos Pegasus Soluciones se despliega en **Oracle Cloud Infrastructure (OCI)**. Los microservicios ejecutan en instancias OCI Compute (Ubuntu 22.04 LTS) y clústeres de Kubernetes (OCI OKE). La capa de persistencia utiliza OCI Autonomous Database y MySQL HeatWave."*

---

### Ejemplo 3: Manejo de Consultas Fuera de Dominio (Anti-Alucinación)
> **Usuario:** `¿Cuál es el menú del almuerzo en la cafetería?`  
> **Agente:** *"La información consultada no se encuentra disponible en la base de conocimiento oficial de Santos Pegasus Soluciones."*

---

## ☁️ Despliegue en Oracle Cloud Infrastructure (OCI)

El proyecto fue desplegado y puesto en producción dentro de un servidor en la nube **OCI Compute Instance** en la región **South America (Santiago - `sa-santiago-1`)**.

### Especificaciones del Servidor en Nube:
- **Proveedor:** Oracle Cloud Infrastructure (OCI)
- **Servicio:** OCI Compute (VM Instance)
- **Sistema Operativo:** Ubuntu 22.04 LTS
- **IP Pública OCI:** `http://129.146.88.10:8501`
- **Puerto de Regla de Ingesta:** `8501` (Protocolo TCP habilitado en la VCN Security List)

### Comandos de Despliegue Ejecutados en la Instancia OCI:
```bash
# 1. Actualización de paquetes del sistema e instalación de Git/Python
sudo apt update && sudo apt install python3-pip python3-venv git -y

# 2. Clonación del repositorio oficial
git clone https://github.com/Briansalazarh/alura-agente-rag.git
cd alura-agente-rag

# 3. Creación del entorno virtual e instalación
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 4. Configuración de reglas de red local y ejecución persistente
sudo iptables -F
nohup streamlit run app.py --server.port 8501 --server.address 0.0.0.0 &
```

### 📸 Evidencia Visual del Despliegue en Producción:

#### Vista 1: Consulta Inicial en OCI Compute (IP: 129.146.88.10)
![Evidencia de Ejecución Parte 1](evidencia_app.png)
*Figura 1: Interfaz del Agente RAG procesando la consulta técnica desde la IP pública de Oracle Cloud Infrastructure.*

#### Vista 2: Respuesta Sintetizada Completa y Trazabilidad
![Evidencia de Ejecución Parte 2](evidencia_app_2.png)
*Figura 2: Respuesta técnica en lenguaje natural y desglose de extractos de la base de conocimiento.*
---

## 🛡️ Buenas Prácticas de Seguridad

1. **Gestión de Secretos:** Las claves de API (`GOOGLE_API_KEY`) no se encuentran hardcodeadas en ningún archivo del código fuente.
2. **Exclusión de Git (`.gitignore`):** El archivo `.env` que almacena credenciales locales se encuentra explícitamente ignorado para evitar fugas de seguridad en el repositorio público.
3. **Inyección en Tiempo de Ejecución:** La aplicación soporta el ingreso de la API Key directamente mediante una casilla tipo `password` en el cliente web Streamlit, almacenando la credencial temporalmente en memoria RAM durante la sesión.

---

## 📜 Créditos y Licencia

- **Autor:** Brian Salazar ([@Briansalazarh](https://github.com/Briansalazarh))
- **Programa:** Oracle Next Education (ONE) - Cohorte G10
- **Formación:** Tech AI Builder (Desarrollo y Orquestación con IA Generativa)
- **Plataformas de Formación:** Oracle & Alura Latam
- **Licencia:** Proyecto educativo desarrollado bajo la Licencia MIT.
