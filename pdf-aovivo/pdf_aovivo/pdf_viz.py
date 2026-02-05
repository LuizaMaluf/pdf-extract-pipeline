import os
import camelot
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt

file_name = 'Redrex - Fatura (6)'
path = os.path.abspath(f"pdf_aovivo/files/pdf/redrex/{file_name}.pdf")

tables = camelot.read_pdf(
    path,
    pages='1-end',
    flavor='stream',
    table_areas=['65, 558, 500, 298'], # delimita um retângulo menor onde é a tabela (acuracia de 94%)
    columns=["65, 107, 156, 212, 280, 336, 383, 450"], # delimita as colunas (acuracia de 100%)
    strip_text=" .\n" #sempre que tiver, entrenda que é o próximo
)

print(tables[0].parsing_report)

# Para mostrar a imagem
#fig = camelot.plot(tables[0], kind="contour")
#fig.savefig("plr_contour_page1_2.png", dpi=300, bbox_inches="tight")

# camelot.plot(tables[0], kind="contour")

# plt.show()

print(tables[0].df)


print("Pause")

