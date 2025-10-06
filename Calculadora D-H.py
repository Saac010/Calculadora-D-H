# -- coding: utf-8 --
import sympy as sp
import customtkinter as ctk

# -----------------------------
# Función para crear una matriz de transformación DH
# -----------------------------
def dh_matrix(theta, d, a, alpha):
    """
    Crea una matriz de transformación homogénea de Denavit-Hartenberg.
    Los ángulos deben estar en radianes.
    """
    return sp.Matrix([
        [sp.cos(theta), -sp.sin(theta)*sp.cos(alpha),  sp.sin(theta)*sp.sin(alpha), a*sp.cos(theta)],
        [sp.sin(theta),  sp.cos(theta)*sp.cos(alpha), -sp.cos(theta)*sp.sin(alpha), a*sp.sin(theta)],
        [0,              sp.sin(alpha),                sp.cos(alpha),                d],
        [0,              0,                            0,                            1]
    ])

# -----------------------------
# Función para calcular y actualizar la matriz en la interfaz
# -----------------------------
def calcular_y_actualizar_matriz():
    """
    Recupera los valores numéricos, calcula la matriz final y actualiza
    las celdas de la cuadrícula de resultados en la GUI.
    """
    try:
        T_final = sp.eye(4)  # Inicia como matriz identidad 4x4
        for i in range(6):
            # Obtener y convertir los valores de la tabla (d, θ, a, α)
            d         = float(entries[i][0].get())
            theta_deg = float(entries[i][1].get())
            a         = float(entries[i][2].get())
            alpha_deg = float(entries[i][3].get())

            # Convertir ángulos a radianes
            theta_rad = theta_deg * sp.pi / 180
            alpha_rad = alpha_deg * sp.pi / 180

            # Multiplicar por la matriz de la articulación actual
            T_i = dh_matrix(theta_rad, d, a, alpha_rad)
            T_final = T_final * T_i

        # Evaluar la matriz final a valores numéricos
        T06_evaluada = T_final.evalf()

        # --- Actualizar la interfaz ---
        for r in range(4):
            for c in range(4):
                celda_widget = result_matrix_widgets[r][c]
                valor_numerico = T06_evaluada[r, c]
                celda_widget.configure(state="normal")
                celda_widget.delete(0, "end")
                celda_widget.insert(0, f"{valor_numerico:.4f}")
                celda_widget.configure(state="disabled")

        status_label.configure(text="Matriz calculada y actualizada correctamente.", text_color="green")

    except Exception as e:
        status_label.configure(text=f"Error: {e}. Revisa los valores de entrada.", text_color="red")


# -----------------------------
# Configuración de la Interfaz Gráfica
# -----------------------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Calculadora de Matriz DH Interactiva")
app.geometry("800x750")

main_frame = ctk.CTkFrame(app)
main_frame.pack(pady=20, padx=20, fill="both", expand=True)

# --- Frame para la tabla de parámetros de entrada ---
params_frame = ctk.CTkFrame(main_frame)
params_frame.pack(pady=10, padx=10, fill="x")
params_frame.grid_columnconfigure((1, 2, 3, 4), weight=1)

# Encabezados correctos para los parámetros DH
labels_dh = ["Articulación", "d (m)", "θ (°)", "a (m)", "α (°)"]
for col, label_text in enumerate(labels_dh):
    label = ctk.CTkLabel(params_frame, text=label_text, font=ctk.CTkFont(weight="bold"))
    label.grid(row=0, column=col, padx=10, pady=10)

entries = []
initial_dh_values = [["0", "0", "0", "0"] for _ in range(6)]

for i in range(6):
    row_entries = []
    label = ctk.CTkLabel(params_frame, text=f"{i+1}")
    label.grid(row=i + 1, column=0, padx=5)
    for j in range(4):
        entry = ctk.CTkEntry(params_frame, width=120, justify='center')
        entry.grid(row=i + 1, column=j + 1, padx=10, pady=5)
        entry.insert(0, initial_dh_values[i][j])
        row_entries.append(entry)
    entries.append(row_entries)

# --- Botón de Cálculo ---
calculate_button = ctk.CTkButton(main_frame, text="Calcular y Actualizar Matriz", command=calcular_y_actualizar_matriz)
calculate_button.pack(pady=20)

# --- Frame para la Matriz de Resultados ---
resultado_frame = ctk.CTkFrame(main_frame)
resultado_frame.pack(pady=10, padx=10, expand=True)
resultado_frame.grid_columnconfigure((0, 1, 2, 3), weight=1)

ctk.CTkLabel(
    resultado_frame,
    text="Matriz de Transformación Homogénea Final",
    font=ctk.CTkFont(size=16, weight="bold")
).grid(row=0, column=0, columnspan=4, pady=(5, 15))

# Cuadrícula 4x4 para los resultados
result_matrix_widgets = []
for r in range(4):
    row_widgets = []
    for c in range(4):
        cell = ctk.CTkEntry(resultado_frame, width=110, justify='center', font=ctk.CTkFont(size=14, family="Courier"))
        cell.grid(row=r + 1, column=c, padx=5, pady=5)
        cell.insert(0, "0.0000")
        cell.configure(state="disabled")
        row_widgets.append(cell)
    result_matrix_widgets.append(row_widgets)

# --- Etiqueta de Estado ---
status_label = ctk.CTkLabel(main_frame, text="Introduce los parámetros y presiona Calcular.", text_color="gray")
status_label.pack(pady=(10, 5), side="bottom")

# Iniciar la aplicación
app.mainloop()
