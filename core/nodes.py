from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
from core.state import DataMentorState

llm = OllamaLLM(model="llama3", temperature=0.1)

def supervisor_node(state: DataMentorState) -> DataMentorState:
    """Node 1: Menganalisis masalah dan menentukan rute agent"""
    problem = state["user_problem"]
    prompt = PromptTemplate.from_template(
        "Sebagai AI Supervisor Consultant, analisis masalah berikut:\n"
        "Masalah: '{problem}'\n\n"
        "Tentukan fokus utama dari masalah tersebut. Pilih HANYA SATU kata rute yang paling tepat:\n"
        "- 'data_wrangler' (jika masalah fokus HANYA pada missing values, EDA, dataset mentah, atau cleaning)\n"
        "- 'model_architect' (jika masalah fokus HANYA pada pemilihan algoritma, metrik evaluasi, komparasi Random Forest/XGBoost, dsb)\n"
        "- 'both' (jika pengguna bertanya tentang pembersihan data DAN juga algoritma pemodelannya)\n\n"
        "ATURAN MUTLAK: JAWAB DENGAN SATU KATA RUTE SAJA. DILARANG MEMBERI PENJELASAN ATAU TANDA KUTIP."
    )
    result = (prompt | llm).invoke({"problem": problem}).strip().lower()

    if "both" in result: route = "both"
    elif "model" in result: route = "model_architect"
    else: route = "data_wrangler"

    state["route_decision"] = route
    state["data_analysis"] = "" 
    state["model_analysis"] = ""
    return state

def data_wrangler_node(state: DataMentorState) -> DataMentorState:
    """Node 2A: Spesialis Data & EDA"""
    problem = state["user_problem"]
    prompt = PromptTemplate.from_template(
        "Kamu adalah Senior Data Wrangler. Analisis masalah ini:\n"
        "Masalah: '{problem}'\n\n"
        "Fokuskan jawabanmu pada teknik Exploratory Data Analysis (EDA), strategi penanganan missing values, atau feature engineering yang relevan.\n\n"
        "ATURAN MUTLAK: JAWAB LANGSUNG KE POIN SOLUSI. GUNAKAN BAHASA INDONESIA YANG PROFESIONAL DAN MUDAH DIPAHAMI. DILARANG MENGGUNAKAN KALIMAT AWALAN BAHASA INGGRIS."
    )
    state["data_analysis"] = (prompt | llm).invoke({"problem": problem})
    return state

def model_architect_node(state: DataMentorState) -> DataMentorState:
    """Node 2B: Spesialis Algoritma ML"""
    problem = state["user_problem"]
    prompt = PromptTemplate.from_template(
        "Kamu adalah Machine Learning Architect. Analisis masalah ini:\n"
        "Masalah: '{problem}'\n\n"
        "Fokuskan jawabanmu pada pemilihan algoritma pemodelan (misalnya perbandingan Decision Tree, Random Forest, XGBoost), serta metrik evaluasi yang cocok.\n\n"
        "ATURAN MUTLAK: JAWAB LANGSUNG KE POIN SOLUSI. GUNAKAN BAHASA INDONESIA YANG PROFESIONAL. DILARANG MENGGUNAKAN KALIMAT AWALAN BAHASA INGGRIS."
    )
    state["model_analysis"] = (prompt | llm).invoke({"problem": problem})
    return state

def compiler_node(state: DataMentorState) -> DataMentorState:
    """Node 3: Menggabungkan hasil laporan"""
    data_report = state.get("data_analysis", "")
    model_report = state.get("model_analysis", "")
    
    final_report = ""
    if data_report:
        final_report += "### 📊 Analisis Data Wrangler (EDA & Cleaning)\n" + data_report.strip() + "\n\n"
    if model_report:
        final_report += "### 🧠 Rekomendasi Model Architect (Algoritma)\n" + model_report.strip()

    state["final_report"] = final_report
    return state