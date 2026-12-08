"""Generate synthetic legal test documents; output is explicitly not legal advice or law."""
from pathlib import Path

def generate(output_dir:str="data/sample_legal"):
    out=Path(output_dir);out.mkdir(parents=True,exist_ok=True)
    docs={"fictional_nda.txt":"SYNTHETIC NDA\n1.1 Confidentiality. Each party shall protect Confidential Information using reasonable care.\n1.2 Term. This agreement continues for two years.\n1.3 Return. Recipient must return or destroy copies on written request.\n","fictional_msa.txt":"SYNTHETIC MSA\n1.1 Services. Provider shall provide the described services.\n1.2 Fees. Customer shall pay undisputed invoices within thirty days.\n1.3 Termination. Either party may terminate after an uncured material breach.\n","fictional_dpa.txt":"SYNTHETIC DPA\n1.1 Instructions. Processor shall process personal data only on documented instructions.\n1.2 Security. Processor must apply appropriate security measures.\n"}
    for name,text in docs.items():(out/name).write_text(text)
    return [str(out/name) for name in docs]
if __name__=="__main__":print("\n".join(generate()))
