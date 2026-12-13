import streamlit as st
import re
import pandas as pd
from datetime import datetime
from collections import Counter

# ==========================================
# CONFIGURAÇÃO
# ==========================================

st.set_page_config(
    page_title="Web Security Analyzer",
    page_icon="🛡️",
    layout="wide"
)

MAX_FILE_SIZE = 2 * 1024 * 1024

st.title("🛡️ Web Security Analyzer")
st.caption("Analisador estático de segurança de páginas web")

st.markdown("""
Ferramenta para avaliação preliminar de segurança de arquivos
HTML, CSS, JavaScript e TXT.
""")

# ==========================================
# REGRAS DE SEGURANÇA
# ==========================================

RULES = [
    {
        "name": "Uso de eval()",
        "pattern": r"\beval\s*\(",
        "extensions": [".js", ".html"],
        "severity": "Alto",
        "description": "Execução dinâmica de código pode permitir injeção.",
        "recommendation": "Evite eval(). Utilize alternativas seguras."
    },
    {
        "name": "Uso de Function()",
        "pattern": r"\bnew\s+Function\s*\(",
        "extensions": [".js", ".html"],
        "severity": "Alto",
        "description": "Construção dinâmica de funções JavaScript.",
        "recommendation": "Evite executar código construído dinamicamente."
    },
    {
        "name": "Uso de innerHTML",
        "pattern": r"\.innerHTML\s*=",
        "extensions": [".js", ".html"],
        "severity": "Alto",
        "description": "Pode permitir ataques XSS quando recebe dados não confiáveis.",
        "recommendation": "Prefira textContent ou sanitização adequada."
    },
    {
        "name": "Uso de document.write",
        "pattern": r"document\.write\s*\(",
        "extensions": [".js", ".html"],
        "severity": "Alto",
        "description": "Pode introduzir conteúdo HTML inseguro.",
        "recommendation": "Evite document.write e utilize APIs seguras do DOM."
    },
    {
        "name": "Uso de insertAdjacentHTML",
        "pattern": r"\.insertAdjacentHTML\s*\(",
        "extensions": [".js", ".html"],
        "severity": "Alto",
        "description": "Pode inserir conteúdo HTML não sanitizado.",
        "recommendation": "Valide e sanitize os dados antes da inserção."
    },
    {
        "name": "Manipulação de URL JavaScript",
        "pattern": r"javascript\s*:",
        "extensions": [".html", ".js", ".txt"],
        "severity": "Alto",
        "description": "URL com esquema javascript pode executar código.",
        "recommendation": "Remova URLs javascript e utilize destinos seguros."
    },
    {
        "name": "Evento JavaScript inline",
        "pattern": r"\bon\w+\s*=",
        "extensions": [".html"],
        "severity": "Médio",
        "description": "Manipuladores inline dificultam políticas CSP restritivas.",
        "recommendation": "Utilize arquivos JS externos e addEventListener."
    },
    {
        "name": "Recurso externo HTTP",
        "pattern": r"""(?:src|href|url)\s*[:=]\s*["']?http://""",
        "extensions": [".html", ".css"],
        "severity": "Médio",
        "description": "Recurso externo sem criptografia HTTPS.",
        "recommendation": "Utilize HTTPS para recursos externos."
    },
    {
        "name": "Iframe sem sandbox",
        "pattern": r"<iframe\b(?![^>]*\bsandbox\b)[^>]*>",
        "extensions": [".html"],
        "severity": "Médio",
        "description": "Iframe sem atributo sandbox.",
        "recommendation": "Avalie utilizar sandbox com permissões mínimas."
    },
    {
        "name": "Target blank sem proteção",
        "pattern": r'<a\b(?=[^>]*\btarget\s*=\s*["\']_blank["\'])(?![^>]*\brel\s*=\s*["\'][^"\']*\bnoopener\b)[^>]*>',
        "extensions": [".html"],
        "severity": "Médio",
        "description": "Link abre nova aba sem proteção noopener.",
        "recommendation": 'Adicione rel="noopener noreferrer".'
    },
    {
        "name": "Possível segredo exposto",
        "pattern": r"""(?i)(?:password|passwd|secret|api_key|apikey|access_token)\s*[:=]\s*["'][^"']{6,}["']""",
        "extensions": [".js", ".html", ".css", ".txt"],
        "severity": "Crítico",
        "description": "Possível credencial ou segredo hardcoded.",
        "recommendation": "Remova o segredo e avalie sua rotação."
    },
    {
        "name": "Chave privada exposta",
        "pattern": r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
        "extensions": [".js", ".html", ".css", ".txt"],
        "severity": "Crítico",
        "description": "Possível chave privada no código.",
        "recommendation": "Remova a chave e faça sua rotação imediatamente."
    },
    {
        "name": "Uso de postMessage com origem curinga",
        "pattern": r"\.postMessage\s*\([^;\n]*,\s*['\"]\*['\"]",
        "extensions": [".js", ".html"],
        "severity": "Médio",
        "description": "Mensagem enviada sem restrição de origem.",
        "recommendation": "Restrinja a origem e valide mensagens recebidas."
    },
    {
        "name": "CSS expression",
        "pattern": r"expression\s*\(",
        "extensions": [".css"],
        "severity": "Médio",
        "description": "Uso de expressão CSS potencialmente insegura.",
        "recommendation": "Remova expressões CSS e utilize propriedades padrão."
    },
    {
        "name": "CSS import externo HTTP",
        "pattern": r"@import\s+['\"]?http://",
        "extensions": [".css"],
        "severity": "Médio",
        "description": "Importação de folha de estilo sem HTTPS.",
        "recommendation": "Utilize HTTPS."
    }
]


# ==========================================
# ANALISADOR
# ==========================================

def analyze_file(filename, content):

    findings = []
    extension = "." + filename.lower().split(".")[-1]

    lines = content.splitlines()

    for rule in RULES:

        if extension not in rule["extensions"]:
            continue

        for line_number, line in enumerate(lines, start=1):

            if re.search(rule["pattern"], line):

                findings.append({
                    "Arquivo": filename,
                    "Linha": line_number,
                    "Vulnerabilidade": rule["name"],
                    "Severidade": rule["severity"],
                    "Descrição": rule["description"],
                    "Recomendação": rule["recommendation"],
                    "Trecho": line.strip()[:200]
                })

    # Verificações específicas HTML
    if extension == ".html":

        html = content.lower()

        if "<meta" not in html or "content-security-policy" not in html:
            findings.append({
                "Arquivo": filename,
                "Linha": 1,
                "Vulnerabilidade": "CSP não identificada",
                "Severidade": "Médio",
                "Descrição": "Não foi encontrada uma política CSP via meta tag.",
                "Recomendação": "Configure CSP preferencialmente por cabeçalho HTTP.",
                "Trecho": "Content-Security-Policy"
            })

        if "<form" in html:

            for i, line in enumerate(lines, start=1):
                if "<form" in line.lower():

                    findings.append({
                        "Arquivo": filename,
                        "Linha": i,
                        "Vulnerabilidade": "Revisar segurança do formulário",
                        "Severidade": "Baixo",
                        "Descrição": "Formulário identificado. Proteções do servidor não podem ser verificadas.",
                        "Recomendação": "Verifique CSRF, validação server-side e proteção de dados.",
                        "Trecho": line.strip()[:200]
                    })

    return findings


# ==========================================
# UPLOAD
# ==========================================

st.subheader("📂 Envio dos arquivos")

uploaded_files = st.file_uploader(
    "Selecione os arquivos para análise",
    type=["txt", "html", "css", "js"],
    accept_multiple_files=True
)

# ==========================================
# EXECUÇÃO
# ==========================================

if uploaded_files:

    if st.button("🔍 Iniciar análise de segurança",
                 type="primary"):

        all_findings = []
        valid_files = 0

        for uploaded_file in uploaded_files:

            if uploaded_file.size > MAX_FILE_SIZE:
                st.warning(
                    f"{uploaded_file.name}: arquivo excede 2 MB."
                )
                continue

            try:
                content = uploaded_file.getvalue().decode(
                    "utf-8-sig",
                    errors="replace"
                )

                results = analyze_file(
                    uploaded_file.name,
                    content
                )

                all_findings.extend(results)
                valid_files += 1

            except Exception as error:
                st.error(
                    f"Erro ao analisar {uploaded_file.name}: {error}"
                )

        # ==================================
        # RESULTADOS
        # ==================================

        st.divider()
        st.subheader("📊 Resultado da análise")

        counter = Counter(
            item["Severidade"] for item in all_findings
        )

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Arquivos analisados", valid_files)
        c2.metric("Críticos", counter["Crítico"])
        c3.metric("Altos", counter["Alto"])
        c4.metric("Médios", counter["Médio"])

        st.metric("Total de ocorrências", len(all_findings))

        if all_findings:

            df = pd.DataFrame(all_findings)

            st.subheader("🚨 Vulnerabilidades identificadas")

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            # Filtro
            st.subheader("🔎 Filtrar resultados")

            severity_filter = st.multiselect(
                "Severidade",
                ["Crítico", "Alto", "Médio", "Baixo"],
                default=["Crítico", "Alto", "Médio", "Baixo"]
            )

            filtered = df[
                df["Severidade"].isin(severity_filter)
            ]

            st.dataframe(
                filtered,
                use_container_width=True,
                hide_index=True
            )

            # ==================================
            # RELATÓRIO
            # ==================================

            report = []

            report.append("RELATÓRIO DE SEGURANÇA WEB")
            report.append("=" * 50)
            report.append(
                f"Data: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}"
            )
            report.append(
                f"Arquivos analisados: {valid_files}"
            )
            report.append(
                f"Ocorrências: {len(all_findings)}"
            )
            report.append("")

            for item in all_findings:

                report.append("-" * 50)
                report.append(
                    f"Arquivo: {item['Arquivo']}"
                )
                report.append(
                    f"Linha: {item['Linha']}"
                )
                report.append(
                    f"Risco: {item['Severidade']}"
                )
                report.append(
                    f"Vulnerabilidade: {item['Vulnerabilidade']}"
                )
                report.append(
                    f"Descrição: {item['Descrição']}"
                )
                report.append(
                    f"Recomendação: {item['Recomendação']}"
                )
                report.append(
                    f"Trecho: {item['Trecho']}"
                )

            report_text = "\n".join(report)

            st.download_button(
                "📥 Baixar relatório de segurança",
                data=report_text,
                file_name="relatorio_seguranca_web.txt",
                mime="text/plain"
            )

        else:

            st.success(
                "Nenhuma ocorrência das regras configuradas foi identificada."
            )

        st.info(
            "A ausência de ocorrências não significa que a aplicação "
            "está livre de vulnerabilidades."
        )

else:

    st.info(
        "Envie arquivos TXT, HTML, CSS ou JS para começar."
    )


# ==========================================
# RODAPÉ
# ==========================================

st.divider()

st.caption("""
Web Security Analyzer | Análise estática defensiva

Esta ferramenta não executa o código enviado, não testa servidores
remotos e não comprova a ausência de vulnerabilidades.
""")