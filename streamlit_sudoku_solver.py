import streamlit as st
import numpy as np
import time

st.set_page_config(page_title="Sudoku Solver", page_icon="🔢", layout="wide")

# Custom CSS for sudoku grid
st.markdown("""
<style>
    .sudoku-cell {
        width: 50px;
        height: 50px;
        text-align: center;
        font-size: 20px;
        font-weight: bold;
    }
    .sudoku-grid {
        display: grid;
        grid-template-columns: repeat(9, 1fr);
        gap: 2px;
        max-width: 500px;
        margin: auto;
    }
    .big-font {
        font-size: 40px !important;
        font-weight: bold;
    }
    div[data-testid="column"]:nth-child(3),
    div[data-testid="column"]:nth-child(6) {
        border-right: 3px solid #ddd;
        padding-right: 8px;
        margin-right: 8px;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'board' not in st.session_state:
    st.session_state.board = [[0 for _ in range(9)] for _ in range(9)]
    st.session_state.original_board = [[0 for _ in range(9)] for _ in range(9)]
    st.session_state.solved = False
    st.session_state.solving = False

def is_valid(board, row, col, num):
    """Check if placing num at board[row][col] is valid"""
    # Check row
    for x in range(9):
        if board[row][x] == num:
            return False
    
    # Check column
    for x in range(9):
        if board[x][col] == num:
            return False
    
    # Check 3x3 box
    start_row = row - row % 3
    start_col = col - col % 3
    for i in range(3):
        for j in range(3):
            if board[i + start_row][j + start_col] == num:
                return False
    
    return True

def solve_sudoku(board):
    """Solve sudoku using backtracking"""
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                for num in range(1, 10):
                    if is_valid(board, i, j, num):
                        board[i][j] = num
                        
                        if solve_sudoku(board):
                            return True
                        
                        board[i][j] = 0
                
                return False
    return True

def print_board_text(board):
    """Print board in text format"""
    output = []
    for i in range(9):
        if i % 3 == 0 and i != 0:
            output.append("-" * 21)
        row_str = ""
        for j in range(9):
            if j % 3 == 0 and j != 0:
                row_str += "| "
            row_str += str(board[i][j]) + " "
        output.append(row_str)
    return "\n".join(output)

def create_sudoku_grid(board, original_board, editable=True):
    """Create an interactive sudoku grid"""
    st.markdown("### Sudoku Grid")
    
    # Create grid row by row with visual separators
    for row in range(9):
        # Create 11 columns: 9 for cells + 2 for vertical separators
        cols = st.columns([1, 1, 1, 0.2, 1, 1, 1, 0.2, 1, 1, 1])
        col_indices = [0, 1, 2, 4, 5, 6, 8, 9, 10]  # Skip columns 3 and 7 (separators)
        
        for idx, col in enumerate(range(9)):
            with cols[col_indices[idx]]:
                cell_value = board[row][col]
                is_original = original_board[row][col] != 0
                
                # Display cell
                if is_original:
                    # Original cells (non-editable, shown in bold)
                    st.markdown(f"<p style='font-size: 28px; font-weight: bold; margin: 0; text-align: center;'>{cell_value if cell_value != 0 else ''}</p>", unsafe_allow_html=True)
                elif editable:
                    # Editable cells
                    new_value = st.text_input(
                        label="",
                        value=str(cell_value) if cell_value != 0 else "",
                        max_chars=1,
                        key=f"cell_{row}_{col}",
                        label_visibility="collapsed"
                    )
                    
                    # Update board with new value
                    if new_value.isdigit() and 1 <= int(new_value) <= 9:
                        board[row][col] = int(new_value)
                    elif new_value == "":
                        board[row][col] = 0
                else:
                    # Solved cells (non-editable)
                    if cell_value != 0:
                        st.markdown(f"<p style='color: #4FC3F7; font-size: 28px; font-weight: bold; margin: 0; text-align: center;'>{cell_value}</p>", 
                                  unsafe_allow_html=True)
        
        # Add vertical separators
        with cols[3]:
            st.markdown("<div style='border-left: 2px solid #555; height: 40px;'></div>", unsafe_allow_html=True)
        with cols[7]:
            st.markdown("<div style='border-left: 2px solid #555; height: 40px;'></div>", unsafe_allow_html=True)
        
        # Add spacing between 3x3 boxes
        if row in [2, 5]:
            st.markdown("---")

# Title
st.markdown('<p class="big-font">🔢 Sudoku Solver</p>', unsafe_allow_html=True)
st.markdown("Enter your Sudoku puzzle and let the algorithm solve it!")

# Sidebar
st.sidebar.header("⚙️ Options")

if st.sidebar.button("🎲 Load Example Puzzle", use_container_width=True):
    # Example puzzle (easy)
    example = [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9]
    ]
    st.session_state.board = [row[:] for row in example]
    st.session_state.original_board = [row[:] for row in example]
    st.session_state.solved = False
    st.rerun()

if st.sidebar.button("🗑️ Clear Board", use_container_width=True):
    st.session_state.board = [[0 for _ in range(9)] for _ in range(9)]
    st.session_state.original_board = [[0 for _ in range(9)] for _ in range(9)]
    st.session_state.solved = False
    st.rerun()

st.sidebar.markdown("---")

with st.sidebar.expander("📖 How to Use"):
    st.markdown("""
    1. **Enter your puzzle**: Click on cells and type numbers 1-9
    2. **Load example**: Try the example puzzle to see how it works
    3. **Solve**: Click the 'Solve Sudoku' button
    4. **Clear**: Start over with a fresh grid
    
    **Tips:**
    - Leave cells empty (0) for unknown values
    - Original numbers are shown in **bold**
    - Solved numbers appear in <span style='color: blue;'>**blue**</span>
    """, unsafe_allow_html=True)

with st.sidebar.expander("ℹ️ About Sudoku"):
    st.markdown("""
    ### Rules:
    - Fill 9×9 grid with digits 1-9
    - Each row must contain 1-9
    - Each column must contain 1-9
    - Each 3×3 box must contain 1-9
    - No repetitions allowed!
    
    ### Algorithm:
    This solver uses **backtracking**:
    1. Find empty cell
    2. Try numbers 1-9
    3. Check if valid
    4. Recursively solve
    5. Backtrack if stuck
    """)

# Main content
col1, col2 = st.columns([2, 1])

with col1:
    if not st.session_state.solved:
        # Editable grid
        create_sudoku_grid(st.session_state.board, st.session_state.original_board, editable=True)
        
        st.markdown("---")
        
        col_solve, col_save = st.columns(2)
        
        with col_solve:
            if st.button("🧠 Solve Sudoku", type="primary", use_container_width=True):
                # Save original board
                st.session_state.original_board = [row[:] for row in st.session_state.board]
                
                # Check if board is empty
                if all(cell == 0 for row in st.session_state.board for cell in row):
                    st.error("❌ Please enter a puzzle first!")
                else:
                    # Solve
                    with st.spinner("Solving..."):
                        board_copy = [row[:] for row in st.session_state.board]
                        
                        if solve_sudoku(board_copy):
                            st.session_state.board = board_copy
                            st.session_state.solved = True
                            st.rerun()
                        else:
                            st.error("❌ No solution exists for this puzzle!")
        
        with col_save:
            if st.button("💾 Save Current State", use_container_width=True):
                st.session_state.original_board = [row[:] for row in st.session_state.board]
                st.success("✅ Current state saved!")
    
    else:
        # Show solved board
        st.success("✅ Puzzle Solved!")
        create_sudoku_grid(st.session_state.board, st.session_state.original_board, editable=False)
        
        st.markdown("---")
        
        if st.button("🔄 Solve Another Puzzle", type="primary", use_container_width=True):
            st.session_state.board = [[0 for _ in range(9)] for _ in range(9)]
            st.session_state.original_board = [[0 for _ in range(9)] for _ in range(9)]
            st.session_state.solved = False
            st.rerun()

with col2:
    st.markdown("### 📊 Board Info")
    
    # Count filled cells
    filled_cells = sum(1 for row in st.session_state.board for cell in row if cell != 0)
    empty_cells = 81 - filled_cells
    
    st.metric("Filled Cells", filled_cells)
    st.metric("Empty Cells", empty_cells)
    
    if st.session_state.solved:
        st.success("🎉 Complete!")
    else:
        progress = filled_cells / 81
        st.progress(progress)
    
    st.markdown("---")
    
    # Text representation
    with st.expander("📝 Text View"):
        st.code(print_board_text(st.session_state.board))
    
    # Example puzzles
    with st.expander("🎯 More Examples"):
        if st.button("Hard Puzzle", use_container_width=True):
            hard = [
                [0, 0, 0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 3, 0, 8, 5],
                [0, 0, 1, 0, 2, 0, 0, 0, 0],
                [0, 0, 0, 5, 0, 7, 0, 0, 0],
                [0, 0, 4, 0, 0, 0, 1, 0, 0],
                [0, 9, 0, 0, 0, 0, 0, 0, 0],
                [5, 0, 0, 0, 0, 0, 0, 7, 3],
                [0, 0, 2, 0, 1, 0, 0, 0, 0],
                [0, 0, 0, 0, 4, 0, 0, 0, 9]
            ]
            st.session_state.board = [row[:] for row in hard]
            st.session_state.original_board = [row[:] for row in hard]
            st.session_state.solved = False
            st.rerun()
        
        if st.button("Medium Puzzle", use_container_width=True):
            medium = [
                [0, 0, 0, 6, 0, 0, 4, 0, 0],
                [7, 0, 0, 0, 0, 3, 6, 0, 0],
                [0, 0, 0, 0, 9, 1, 0, 8, 0],
                [0, 0, 0, 0, 0, 0, 0, 0, 0],
                [0, 5, 0, 1, 8, 0, 0, 0, 3],
                [0, 0, 0, 3, 0, 6, 0, 4, 5],
                [0, 4, 0, 2, 0, 0, 0, 6, 0],
                [9, 0, 3, 0, 0, 0, 0, 0, 0],
                [0, 2, 0, 0, 0, 0, 1, 0, 0]
            ]
            st.session_state.board = [row[:] for row in medium]
            st.session_state.original_board = [row[:] for row in medium]
            st.session_state.solved = False
            st.rerun()
