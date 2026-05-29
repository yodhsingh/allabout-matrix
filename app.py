import gradio as gr
import pandas as pd
import numpy as np

# Default fallback fallback matrix
dummy = pd.DataFrame([
    [1.0, 0.0, 3.0, 1.0],
    [2.0, 4.0, 4.0, 1.0],
    [1.0, 0.0, 0.0, 1.0]
], columns=["Col 1", "Col 2", "Col 3", "Col 4"])

# =====================================================
# 1. FILE PARSER ENGINE
# =====================================================
def parse_matrix_file(file):
    if file is None:
        return dummy
    
    filename = file.name.lower()
    try:
        if filename.endswith(".csv"):
            df = pd.read_csv(file.name, header=None)
        elif filename.endswith(".txt"):
            with open(file.name, "r", encoding="utf-8") as f:
                text = f.read()
            rows = []
            expected_cols = None
            for line in text.strip().split("\n"):
                if not line.strip(): 
                    continue
                row = list(map(float, line.split(","))) if "," in line else list(map(float, line.split()))
                if expected_cols is None:
                    expected_cols = len(row)
                if len(row) != expected_cols:
                    raise gr.Error("Invalid matrix: All rows must have an equal number of columns.")
                rows.append(row)
            df = pd.DataFrame(rows)
        else:
            return dummy
            
        df.columns = [f"Col {i+1}" for i in range(len(df.columns))]
        return df
    except Exception as e:
        raise gr.Error(f"Error parsing file: {str(e)}")

# =====================================================
# 2. CORE MATHEMATICAL GAUSS-JORDAN ALGORITHM
# =====================================================
def compute_rref_and_rank(df):
    if df is None or len(df) == 0:
        raise gr.Error("Please upload or enter a valid matrix.")
        
    matrix = np.array(df, dtype=float)
    nrows, ncols = matrix.shape
    epsilon = 1e-10
    
    steps = [{"operation": "Original Matrix", "matrix": matrix.copy(), "type": "initial"}]
    pivot_positions = []
    pivot_row = 0
    
    for col in range(ncols):
        if pivot_row >= nrows:
            break
            
        # Partial pivoting for stability
        max_row = np.argmax(np.abs(matrix[pivot_row:nrows, col])) + pivot_row
        if abs(matrix[max_row, col]) < epsilon:
            continue
            
        if abs(matrix[pivot_row, col]) < epsilon and max_row != pivot_row:
            matrix[[pivot_row, max_row]] = matrix[[max_row, pivot_row]]
            steps.append({"operation": f"R{pivot_row + 1} ↔ R{max_row + 1}", "matrix": matrix.copy(), "type": "swap"})
            
        pivot_val = matrix[pivot_row, col]
        pivot_positions.append((pivot_row, col))
        
        # Scale row to create a leading 1
        if abs(pivot_val - 1.0) > epsilon:
            matrix[pivot_row] /= pivot_val
            matrix[np.abs(matrix) < epsilon] = 0.0
            steps.append({"operation": f"R{pivot_row+1} → R{pivot_row+1}/({pivot_val:.2f})", "matrix": matrix.copy(), "type": "scale"})
            
        # Full-pass vertical sweep elimination
        for i in range(nrows):
            if i == pivot_row: 
                continue
            factor = matrix[i, col]
            if abs(factor) < epsilon: 
                continue
                
            matrix[i] -= factor * matrix[pivot_row]
            matrix[np.abs(matrix) < epsilon] = 0.0
            elim_type = "eliminate_above" if i < pivot_row else "eliminate_below"
            steps.append({"operation": f"R{i + 1} → R{i + 1} - ({factor:.2f})R{pivot_row + 1}", "matrix": matrix.copy(), "type": elim_type})
            
        pivot_row += 1
        
    return {"rref_matrix": matrix, "rank": len(pivot_positions), "pivot_positions": pivot_positions, "steps": steps}

def matrix_to_markdown(matrix, pivot_positions=[]):
    matrix = np.array(matrix)
    nrows, ncols = matrix.shape
    header = ("| " + " | ".join(f"Col {j+1}" for j in range(ncols)) + " |\n")
    divider = ("| " + " | ".join("---" for _ in range(ncols)) + " |\n")
    rows = ""
    
    for i in range(nrows):
        current_row = []
        for j in range(ncols):
            value = matrix[i][j]
            # Pivot Highlight (Cyan)
            if (i, j) in pivot_positions:
                cell = f'<span style="color:#22D3EE; font-weight:bold;">{value:.2f}</span>'
            else:
                cell = f"{value:.2f}"
            current_row.append(cell)
        rows += "| " + " | ".join(current_row) + " |\n"
        
    return header + divider + rows

def get_operation_explanation(step_type):
    explanations = {
        "initial": "Initial matrix before Gaussian elimination begins.",
        "swap": "Rows were swapped to move a non-zero pivot into the active pivot position.",
        "scale": "Pivot row was normalized so the pivot becomes 1.",
        "eliminate_below": "Entries below the pivot were eliminated to create echelon structure.",
        "eliminate_above": "Entries above the pivot were eliminated to obtain Reduced Row Echelon Form (RREF)."
    }
    return explanations.get(step_type, "Matrix transformation applied.")

def format_step_markdown(step_idx, operation, matrix, step_type):
    explanation = get_operation_explanation(step_type)
    matrix_md = matrix_to_markdown(matrix)
    return f"""## Step {step_idx}
### Operation: {operation}
### Type: `{step_type}`
**Explanation:** {explanation}
{matrix_md}
---
"""

def run_ref_visualization(df):
    if df is None or len(df) == 0 or df.shape[1] == 0:
        raise gr.Error("Matrix cannot be empty.")
        
    result = compute_rref_and_rank(df)
    
    original_matrix = result["steps"][0]["matrix"]
    rref_matrix = result["rref_matrix"]
    rank = result["rank"]
    
    summary = f"""# Matrix Analysis
- **Matrix Shape:** {rref_matrix.shape}
- **Rank:** {rank}
- **Pivot Positions:** {result['pivot_positions']}
"""

    original_matrix_md = "## Original Matrix\n\n" + matrix_to_markdown(original_matrix)
    rref_matrix_md = "## Final RREF Matrix\n\n" + matrix_to_markdown(rref_matrix, result["pivot_positions"])
    
    visual_steps = "\n".join(
        format_step_markdown(idx, step['operation'], step['matrix'], step['type'])
        for idx, step in enumerate(result["steps"])
    )
    
    return summary, original_matrix_md, rref_matrix_md, visual_steps

# =====================================================
# 4. GRADIO STREAMLINED UI LAYOUT
# =====================================================
with gr.Blocks() as demo:
    with gr.Group():
        gr.Markdown("""
        # Premium Gaussian Elimination Solver
        Upload your linear system config configuration vector file or interactively modify the structural matrix space directly below.
        """)
        file_input = gr.File(label="Upload Dataset File (.txt, .csv)", file_types=[".txt", ".csv"])
    
    matrix_table = gr.Dataframe(
        value=dummy,
        interactive=True,
        row_count=(3, "dynamic"),
        column_count=(4, "dynamic"),
        label="Interactive Matrix Workspace"
    )
    
    
    compute_button = gr.Button("Compute Row Reduced Echelon Form (RREF)", variant="primary", elem_classes="cyan-btn")
    
    # Simple, clean vertical output layout stack
    summary_output = gr.Markdown()
    
    # 2. COMPARISON ROW: Side-by-side layout for Original vs RREF
    with gr.Row():
        with gr.Column(elem_classes="matrix-card"):
            original_matrix_output = gr.Markdown()
        with gr.Column(elem_classes="matrix-card"):
            rref_matrix_output = gr.Markdown()
            
    with gr.Accordion("Gaussian Elimination Steps", open=False):
        steps_output = gr.Markdown()

    # Functional Event Controllers

    file_input.change(fn=parse_matrix_file, inputs=file_input, outputs=matrix_table)
    compute_button.click(
        fn=run_ref_visualization,
        inputs=matrix_table,
        outputs=[summary_output, original_matrix_output, rref_matrix_output, steps_output]
    )

try:
    with open("style2.css") as f:
        custom_css = f.read()
except:
    custom_css = """
    body {
    font-family: Arial, sans-serif;
}
/* Upload Area /
.upload-pill {
    max-width: 320px;
}
/ Matrix Cards /
.matrix-card {
    padding: 12px;
    border-radius: 12px;
    background: #f8fafc;
    border: 1px solid #dbeafe;
}
/ Buttons /
button {
    border-radius: 10px !important;
    font-weight: 600 !important;
}
/ Markdown Matrix */
table {
    border-collapse: collapse;
}
td, th {
    border: 1px solid #d1d5db;
    padding: 8px;
    text-align: center;
}
"""
    
if __name__ == "__main__":
    demo.launch(
        theme=gr.themes.Soft(),
        css=custom_css,
        share=True,
        debug=True
    )

