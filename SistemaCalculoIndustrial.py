import customtkinter as ctk
import math

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class CalculadoraProjetista(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Sistema de Cálculo Industrial")
        self.geometry("550x650")

        self.materiais = {
            "Barra SAE 1010": 180,
            "Barra laminada SAE 1045": 310,
            "Barra trefilado SAE 1045": 530,
            "Barra de Aço ferramenta P20": 830,
            "Barra de Aluminio (Comum)": 95,
            "Barra de Latão (C360)": 250,
            "Barra de Cobre (Recozido)": 70,
            "Aço Carbono (SAE 1020)": 250,
            "Aço Inox 304": 215,
            "Alumínio 6061-T6": 240,
            "Titânio Grau 5": 880
        }

        self.label_titulo = ctk.CTkLabel(self, text="Análise de Esforços Combinados", font=("Roboto", 22, "bold"))
        self.label_titulo.pack(pady=20)

        self.label_mat = ctk.CTkLabel(self, text="Selecione o Material:")
        self.label_mat.pack()
        
        self.combo_material = ctk.CTkComboBox(self, values=list(self.materiais.keys()), width=350)
        self.combo_material.set("Barra laminada SAE 1045")
        self.combo_material.pack(pady=5)

        self.entry_raio = ctk.CTkEntry(self, placeholder_text="Raio do eixo (mm)", width=350)
        self.entry_raio.pack(pady=10)

        self.entry_torque = ctk.CTkEntry(self, placeholder_text="Torque aplicado (N.m)", width=350)
        self.entry_torque.pack(pady=10)

        self.entry_forca = ctk.CTkEntry(self, placeholder_text="Força axial (N)", width=350)
        self.entry_forca.pack(pady=10)

        self.btn_calcular = ctk.CTkButton(self, text="CALCULAR E VERIFICAR", command=self.calcular, 
                                         fg_color="#2c3e50", hover_color="#34495e", font=("Roboto", 14, "bold"))
        self.btn_calcular.pack(pady=25)

        self.result_box = ctk.CTkTextbox(self, width=450, height=220, font=("Consolas", 12))
        self.result_box.pack(pady=10)

    def calcular(self):
        try:
            r_mm = float(self.entry_raio.get())
            r_m = r_mm / 1000
            torque = float(self.entry_torque.get())
            forca = float(self.entry_forca.get())
            
            material_sel = self.combo_material.get()
            escoamento = self.materiais[material_sel]

            area = math.pi * (r_m**2)
            J = (math.pi * (r_m**4)) / 2 
            
            sigma_norm = (forca / area) / 1e6  
            tau_max = (torque * r_m / J) / 1e6 

            sigma_vm = math.sqrt(sigma_norm**2 + 3 * (tau_max**2))
            fs = escoamento / sigma_vm if sigma_vm > 0 else 0

            self.result_box.delete("1.0", "end")

            res = f"RELATÓRIO TÉCNICO: {material_sel}\n"
            res += "="*45 + "\n"
            res += f"Tensão Normal (σ):        {sigma_norm:.2f} MPa\n"
            res += f"Tensão Cisalhamento (τ):  {tau_max:.2f} MPa\n"
            res += f"Tensão Von Mises (σ_vm):  {sigma_vm:.2f} MPa\n"
            res += f"Limite de Escoamento:     {escoamento:.2f} MPa\n"
            res += "-"*45 + "\n"
            res += f"Fator de Segurança (FS):  {fs:.2f}\n"
            res += "="*45 + "\n"

            if sigma_vm > escoamento:
                res += "STATUS: [!] FALHA - Tensão acima do limite!"
                self.result_box.configure(text_color="#e74c3c")
            elif fs < 1.5:
                res += "STATUS: [!] ATENÇÃO - FS abaixo do recomendado (1.5)"
                self.result_box.configure(text_color="#f39c12")
            else:
                res += "STATUS: [OK] PROJETO SEGURO"
                self.result_box.configure(text_color="#2ecc71")

            self.result_box.insert("0.0", res)

        except ValueError:
            self.result_box.delete("1.0", "end")
            self.result_box.insert("0.0", "ERRO: Entrada de dados inválida.")
        except ZeroDivisionError:
            self.result_box.delete("1.0", "end")
            self.result_box.insert("0.0", "ERRO: O raio não pode ser zero.")

if __name__ == "__main__":
    app = CalculadoraProjetista()
    app.mainloop()