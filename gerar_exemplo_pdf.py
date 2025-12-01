from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def gerar_pdf_exemplo(nome_arquivo="hemograma_exemplo11.pdf"):
    c = canvas.Canvas(nome_arquivo, pagesize=A4)
    c.setFont("Helvetica", 12)
    y = 800

    linhas = [
        "Laboratório Vida e Saúde",
        "Exame: Hemograma Completo",
        "Paciente: luccas",
        "Idade: 34 anos",
        "Sexo: Masculino",
        "Data da coleta: 08/11/2025",
        "",
        "Parâmetro                Resultado      Unidade        Valores de Referência",
        "Hemoglobina              15.8           g/dL           13.0 – 17.0",
        "Hematócrito              36.5           %              40 – 52",
        "Hemácias (RBC)           4.2            milhões/µL     4.5 – 6.0",
        "VCM                      82.0           fL             80 – 100",
        "HCM                      26.5           pg             27 – 32",
        "CHCM                     31.2           g/dL           31 – 36",
        "RDW                      10.8           %              10 – 15",
        "Reticulócitos            1.2            %              0.5 – 2.5",
        "",
        "Responsável técnico: Dra. Mariana Costa - CRBio 10234"
    ]

    for linha in linhas:
        c.drawString(60, y, linha)
        y -= 22

    c.save()
    print(f"✅ Arquivo '{nome_arquivo}' criado com sucesso!")

if __name__ == "__main__":
    gerar_pdf_exemplo()
