from datetime import datetime
import os
from dotenv import load_dotenv
import fdb
import openpyxl
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from tkcalendar import DateEntry

load_dotenv()

def gerar_relatorio(datainicio, datafinal):
    try:
        conest = fdb.connect(
            dsn=os.getenv("FB_DB_ESTOQUE_DSN"),
            user=os.getenv("FB_USER"),
            password=os.getenv("FB_PASSWORD")
        )
        curest = conest.cursor()

        consulta_sql = """SELECT DATA, FORNECEDORNOME, NUMERO, ICMSSUBVALOR, IPIVALOR, TOTALPRODUTOS, TOTALNOTA
                          FROM NFCOMPRA 
                          WHERE STATUS <> 0 
                          AND LOWER(NFENATUREZA) NOT LIKE '%boni%' 
                          AND DATA BETWEEN ? AND ?"""

        curest.execute(consulta_sql, (datainicio, datafinal))
        resultadosest = curest.fetchall()

        wb = openpyxl.Workbook()
        sheet = wb.active
        sheet.append(["Data", "Fornecedor", "NumeroNF", "ValorICMSSub",
                      "ValorIPI", "TotalProdutos", "TotalNota"])

        for resultado in resultadosest:
            sheet.append(list(resultado))
            ultima_linha = sheet.max_row
            celula_data = sheet.cell(row=ultima_linha, column=1)
            celula_data.number_format = 'DD/MM/YYYY'

        for linha in sheet.iter_rows(min_row=2, min_col=4, max_col=7):
            for celula in linha:
                celula.number_format = 'R$ * #,##0.00'

        sheet.column_dimensions["A"].width = 11
        sheet.column_dimensions["B"].width = 56
        sheet.column_dimensions["C"].width = 11
        sheet.column_dimensions["D"].width = 13
        sheet.column_dimensions["E"].width = 11
        sheet.column_dimensions["F"].width = 13
        sheet.column_dimensions["G"].width = 12

        wb.save("RelatorioNotas.xlsx")
        messagebox.showinfo("Sucesso", "Relatório gerado com sucesso!")

    except Exception as e:
        messagebox.showerror("Erro", f"Ocorreu um erro: {e}")

def ao_clicar():
    di = entrada_inicio.get_date().strftime("%Y-%m-%d")
    df = entrada_fim.get_date().strftime("%Y-%m-%d")
    gerar_relatorio(di, df)

# Interface com Tkinter + tkcalendar
janela = tk.Tk()
janela.title("Gerador de Relatório de Notas")

tk.Label(janela, text="Data Início:").grid(row=0, column=0, padx=10, pady=5, sticky="e")
entrada_inicio = DateEntry(janela, width=12, background='darkblue', foreground='white', date_pattern='dd/mm/yyyy')
entrada_inicio.grid(row=0, column=1, pady=5)

tk.Label(janela, text="Data Fim:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
entrada_fim = DateEntry(janela, width=12, background='darkblue', foreground='white', date_pattern='dd/mm/yyyy')
entrada_fim.grid(row=1, column=1, pady=5)

botao_gerar = tk.Button(janela, text="Gerar Relatório", command=ao_clicar)
botao_gerar.grid(row=2, column=0, columnspan=2, pady=15)

janela.mainloop()
