import streamlit as st
import unicodedata

# --- Configuração de Design ---
st.set_page_config(page_title="AibofobiA", page_icon="🔄", layout="centered")

st.markdown("""
    <style>
    .main { background-color: #0d0d0d; }
    .stButton>button {
        width: 100%;
        border-radius: 12px;
        height: 3.5em;
        background-color: #1a1a1a;
        color: #e0e0e0;
        border: 1px solid #333;
        transition: 0.3s;
    }
    .stButton>button:hover { border-color: #007bff; color: #007bff; background-color: #121212; }
    .stSlider [data-baseweb="slider"] { margin-bottom: 40px; }
    div[data-testid="stExpander"] { border: none; }
    </style>
    """, unsafe_allow_html=True)

# --- Lógica de Dados e Processamento ---
@st.cache_data
def carregar_biblioteca():
    # Palavras e Nomes (Modo Solos)
    lista_solos = [
        "Ada", "Ana", "Hanah", "Maram", "Nahan", "Natan", "Oto", "Reinier", "Renner",
        "afã", "aia", "aibofobia", "ala", "ama", "anã", "anilina", "ata", "arara", "asa",
        "ele", "esse", "mamam", "matam", "metem", "mirim", "oco", "omissíssimo", "osso",
        "ovo", "radar", "raiar", "ralar", "rapar", "rasar", "reger", "reler", "reter",
        "rever", "reviver", "rir", "sacas", "saias", "salas", "socos", "sopapos", "sós"
    ]
    
    # Frases (Modo Subi no Ônibus)
    lista_frases = [
        "A base do teto desaba.", "A cara rajada da jararaca.", "Acuda cadela da Leda caduca.",
        "A dama admirou o rim da amada.", "A Daniela ama a lei? Nada!", "Adias a data da saída.",
        "A diva em Argel alegra-me a vida.", "A droga do dote é todo da gorda.", "A gorda ama a droga.",
        "A grama é amarga.", "Aí, Lima falou: 'Olá, família!'.", "Ajudem Edu, já!", "A lupa pula.",
        "A mãe te ama.", "A mala nada na lama.", "Ame o poema.", "A miss é péssima!",
        "Amo Omã. Se Roma me tem amores, amo Omã!", "Anotaram a data da maratona.",
        "A pateta ama até tapa.", "Após a sopa.", "Arara rara.", "À Rita, sátira!",
        "A Rita, sobre vovô, verbos atira.", "A rua Laura.", "Assim a aia ia à missa.",
        "Ato idiota.", "A torre da derrota.", "E até o Papa poeta é.", "Irene ri.",
        "Laço bacana para panaca boçal.", "Lá vou eu em meu eu oval.",
        "Luza Rocelina, a namorada do Manuel, leu na moda da romana: 'anil é cor azul'.",
        "Luz azul.", "Mega bobagem.", "Me vê se a panela da moça é de aço, Madalena Paes, e vem.",
        "Missa é assim.", "O céu sueco.", "O galo ama o lago.", "Olá, galo!",
        "Olé! Maracujá, caju, caramelo.", "O lobo ama o bolo.",
        "O romano acata amores a damas amadas e Roma ataca o namoro.", "O teu dueto.",
        "Ótimo, só eu, que os omito.", "Oto come mocotó.", "O trote torto.",
        "Rir, o breve verbo rir.", "Roma é amor.", "Roma me tem amor.",
        "Saíram o tio e oito Marias.", "Seco de raiva, coloco no colo caviar e doces.",
        "Socorram-me, subi no ônibus em Marrocos.", "Zé de Lima, Rua Laura, mil e dez."
    ]

    # Integração com arquivo externo se existir
    try:
        with open("palavras pt-br.txt", "r", encoding="utf-8") as f:
            for p in f:
                palavra = p.strip()
                if len(palavra) > 1:
                    norm = "".join(c for c in unicodedata.normalize('NFD', palavra) if unicodedata.category(c) != 'Mn').lower()
                    if norm == norm[::-1]:
                        lista_solos.append(palavra)
    except:
        pass

    return sorted(list(set(lista_solos))), lista_frases

solos, frases = carregar_biblioteca()

# --- Controle de Estado ---
if 'area_transferencia' not in st.session_state:
    st.session_state.area_transferencia = []

def add_p(p):
    st.session_state.area_transferencia.append(p)

# --- UI Interface ---
st.title("AibofobiA")

aba1, aba2 = st.tabs(["SOLOS", "SUBI NO ÔNIBUS"])

with aba1:
    # Slider Alfabético (A=0, Z=25)
    alfabeto = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    idx_letra = st.select_slider("Arraste para selecionar a letra inicial", 
                                  options=range(26), 
                                  value=0,
                                  format_func=lambda x: alfabeto[x])
    
    letra_atual = alfabeto[idx_letra]
    filtradas = [p for p in solos if p.upper().startswith(letra_atual)]
    
    if filtradas:
        cols = st.columns(3)
        for i, p in enumerate(filtradas):
            if cols[i % 3].button(p, key=f"s_{p}_{i}"):
                add_p(p)
    else:
        st.info("Não foram encontradas combinações para este valor")

with aba2:
    qtd = st.slider("Selecione a quantidade de palavras", 2, 15, 2)
    
    # Filtro dinâmico de frases
    filtradas_onibus = [f for f in frases if len(f.split()) == qtd]
    
    if filtradas_onibus:
        for f in filtradas_onibus:
            if st.button(f, key=f"f_{f}"):
                add_p(f)
    else:
        st.info("Não foram encontradas combinações para este valor")

# --- Rodapé de Construção ---
st.markdown("---")
texto_final = " ".join(st.session_state.area_transferencia)

# O campo abaixo mantém as palavras mesmo trocando de aba
campo_texto = st.text_input("Sua composição:", value=texto_final)

col_copy, col_del = st.columns(2)

with col_copy:
    if st.button("📋 Copiar Texto"):
        # No Streamlit Web, o usuário seleciona e copia o texto do input
        st.success("Clique no texto acima para copiar!")

with col_del:
    if st.button("🗑️ Apagar Tudo", help="Limpa o campo de construção"):
        st.session_state.area_transferencia = []
        st.rerun()

st.caption("AibofobiA v3.0 | Curadoria 'Toda Matéria' Integrada")
