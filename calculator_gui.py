import tkinter as tk
from tkinter import messagebox, ttk
import math

class ScientificCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Scientific Calculator")
        self.root.geometry("520x720")
        self.root.resizable(False, False)
        
        # Initialize variables
        self.last_result = None
        self.memory = 0
        self.angle_mode = 'deg'  # 'deg' or 'rad'
        self.expression_buffer = ""
        
        # Create display frame with history panel
        self.display_frame = tk.Frame(root)
        self.display_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # History panel
        self.history_frame = tk.LabelFrame(self.display_frame, text="Calculation History", font=('Arial', 12))
        self.history_frame.pack(fill=tk.X, pady=(0, 5))
        self.history_text = tk.Text(self.history_frame, height=8, font=('Courier', 10), bg='#f5f5f5')
        scrollbar = ttk.Scrollbar(self.history_frame, orient=tk.VERTICAL, command=self.history_text.yview)
        self.history_text.configure(yscrollcommand=scrollbar.set)
        self.history_text.pack(fill=tk.BOTH, expand=True, side=tk.LEFT)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Main display with larger font and better styling
        self.display = tk.Entry(self.display_frame, font=('Arial', 28), justify='right', bd=10, relief=tk.FLAT)
        self.display.grid(row=0, column=0, columnspan=7, sticky='ew', padx=5, pady=5)
        
        # Create buttons frame with improved layout
        self.buttons_frame = tk.Frame(root)
        self.buttons_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Define button layout - improved grid structure
        self.create_buttons()
        
        # Add keyboard support
        self.root.bind('<Key>', self.on_key_press)
        
        # Add theme toggle button
        self.theme_var = tk.BooleanVar(value=False)
        self.theme_btn = tk.Button(self.buttons_frame, text="🌙/☀️", command=self.toggle_theme, width=3)
        self.theme_btn.grid(row=10, column=0, padx=5, pady=5)
        
        # Add memory status indicator
        self.memory_label = tk.Label(self.buttons_frame, text="M: 0", font=('Arial', 9), bg='#f5f5f5')
        self.memory_label.grid(row=10, column=6, padx=5, pady=5)
        
        # Add angle mode indicator
        self.angle_label = tk.Label(self.buttons_frame, text="DEG", font=('Arial', 9), bg='#f5f5f5')
        self.angle_label.grid(row=10, column=7, padx=5, pady=5)
        
    def create_buttons(self):
        # Button configuration with enhanced scientific functions
        btn_config = {
            # Row 0 - Clear, Delete, Angle Mode, Constants
            'C': {'row': 0, 'col': 0, 'text': 'C', 'command': self.clear},
            'DEL': {'row': 0, 'col': 1, 'text': 'DEL', 'command': self.delete},
            'DEG/RAD': {'row': 0, 'col': 2, 'text': 'DEG/RAD', 'command': self.toggle_angle_mode},
            'π': {'row': 0, 'col': 3, 'text': 'π', 'command': lambda: self.append('pi')},
            'e': {'row': 0, 'col': 4, 'text': 'e', 'command': lambda: self.append('e')},
            
            # Row 1 - Inverse Trig Functions
            'asin': {'row': 1, 'col': 0, 'text': 'sin⁻¹', 'command': lambda: self.append('asin(')},
            'acos': {'row': 1, 'col': 1, 'text': 'cos⁻¹', 'command': lambda: self.append('acos(')},
            'atan': {'row': 1, 'col': 2, 'text': 'tan⁻¹', 'command': lambda: self.append('atan(')},
            
            # Row 2 - Log functions and Hyperbolic
            'log': {'row': 2, 'col': 0, 'text': 'log', 'command': lambda: self.append('log10(')},
            'ln': {'row': 2, 'col': 1, 'text': 'ln', 'command': lambda: self.append('ln(')},
            'sinh': {'row': 2, 'col': 2, 'text': 'sinh', 'command': lambda: self.append('sinh(')},
            'cosh': {'row': 2, 'col': 3, 'text': 'cosh', 'command': lambda: self.append('cosh(')},
            'tanh': {'row': 2, 'col': 4, 'text': 'tanh', 'command': lambda: self.append('tanh(')},
            
            # Row 3 - Numbers and operators (top)
            '7': {'row': 3, 'col': 0, 'text': '7', 'command': lambda: self.append('7')},
            '8': {'row': 3, 'col': 1, 'text': '8', 'command': lambda: self.append('8')},
            '9': {'row': 3, 'col': 2, 'text': '9', 'command': lambda: self.append('9')},
            '/': {'row': 3, 'col': 3, 'text': '÷', 'command': lambda: self.append('/')},
            '*': {'row': 3, 'col': 4, 'text': '×', 'command': lambda: self.append('*')},
            
            # Row 4 - Numbers and operators (middle)
            '4': {'row': 4, 'col': 0, 'text': '4', 'command': lambda: self.append('4')},
            '5': {'row': 4, 'col': 1, 'text': '5', 'command': lambda: self.append('5')},
            '6': {'row': 4, 'col': 2, 'text': '6', 'command': lambda: self.append('6')},
            '-': {'row': 4, 'col': 3, 'text': '-', 'command': lambda: self.append('-')},
            '+': {'row': 4, 'col': 4, 'text': '+', 'command': lambda: self.append('+')},
            
            # Row 5 - Numbers and operators (bottom)
            '1': {'row': 5, 'col': 0, 'text': '1', 'command': lambda: self.append('1')},
            '2': {'row': 5, 'col': 1, 'text': '2', 'command': lambda: self.append('2')},
            '3': {'row': 5, 'col': 2, 'text': '3', 'command': lambda: self.append('3')},
            '=': {'row': 5, 'col': 3, 'text': '=', 'command': self.calculate},
            
            # Row 6 - Special functions and constants
            '0': {'row': 6, 'col': 0, 'text': '0', 'command': lambda: self.append('0')},
            '.': {'row': 6, 'col': 1, 'text': '.', 'command': lambda: self.append('.')},
            '(': {'row': 6, 'col': 2, 'text': '(', 'command': lambda: self.append('(')},
            ')': {'row': 6, 'col': 3, 'text': ')', 'command': lambda: self.append(')')},
            '^': {'row': 6, 'col': 4, 'text': '^', 'command': lambda: self.append('^')},
            
            # Row 7 - Memory functions and additional scientific
            'MC': {'row': 7, 'col': 0, 'text': 'MC', 'command': self.memory_clear},
            'MR': {'row': 7, 'col': 1, 'text': 'MR', 'command': self.memory_recall},
            'M+': {'row': 7, 'col': 2, 'text': 'M+', 'command': self.memory_add},
            'M-': {'row': 7, 'col': 3, 'text': 'M-', 'command': self.memory_subtract},
            'exp': {'row': 7, 'col': 4, 'text': 'eˣ', 'command': lambda: self.append('exp(')},
            
            # Row 8 - Additional scientific functions
            'abs': {'row': 8, 'col': 0, 'text': '|x|', 'command': lambda: self.append('abs(')},
            '√': {'row': 8, 'col': 1, 'text': '√', 'command': lambda: self.append('sqrt(')},
            '³√': {'row': 8, 'col': 2, 'text': '³√', 'command': lambda: self.append('cbrt(')},
            '!': {'row': 8, 'col': 3, 'text': '!', 'command': lambda: self.append('fact(')},
            '1/x': {'row': 8, 'col': 4, 'text': '1/x', 'command': lambda: self.append('inv(')},
            
            # Row 9 - Additional functions
            'sin': {'row': 9, 'col': 0, 'text': 'sin', 'command': lambda: self.append('sin(')},
            'cos': {'row': 9, 'col': 1, 'text': 'cos', 'command': lambda: self.append('cos(')},
            'tan': {'row': 9, 'col': 2, 'text': 'tan', 'command': lambda: self.append('tan(')},
            'log₂': {'row': 9, 'col': 3, 'text': 'log₂', 'command': lambda: self.append('log2(')},
            'rand': {'row': 9, 'col': 4, 'text': 'rand', 'command': lambda: self.append('rand()')},
        }
        
        # Create buttons
        for key, config in btn_config.items():
            tk.Button(
                self.buttons_frame,
                text=config['text'],
                font=('Arial', 12),
                width=4,
                height=2,
                command=config['command']
            ).grid(row=config['row'], column=config['col'], padx=3, pady=3)
        
        # Add equals button spanning two columns with better styling
        tk.Button(
            self.buttons_frame,
            text='=',
            font=('Arial', 16),
            width=5,
            height=2,
            command=self.calculate,
            bg='#ff6b6b'
        ).grid(row=5, column=3, padx=3, pady=3)
        
    def append(self, value):
        self.display.insert(tk.END, value)
        
    def clear(self):
        self.display.delete(0, tk.END)
        
    def delete(self):
        current = self.display.get()
        if len(current) > 0:
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, current[:-1])
            
    def toggle_angle_mode(self):
        if self.angle_mode == 'deg':
            self.angle_mode = 'rad'
            self.angle_label.config(text="RAD", bg='#e8f5e9')
        else:
            self.angle_mode = 'deg'
            self.angle_label.config(text="DEG", bg='#f5f5f5')
            
    def calculate(self):
        try:
            expression = self.display.get()
            
            # Replace visual operators with Python operators
            expression = expression.replace('^', '**')
            expression = expression.replace('÷', '/')
            expression = expression.replace('×', '*')
            
            # Handle angle mode for trig functions
            if self.angle_mode == 'deg':
                expression = expression.replace('sin(', 'math.sin(math.radians(')
                expression = expression.replace('cos(', 'math.cos(math.radians(')
                expression = expression.replace('tan(', 'math.tan(math.radians(')
            else:  # radian mode
                expression = expression.replace('sin(', 'math.sin(')
                expression = expression.replace('cos(', 'math.cos(')
                expression = expression.replace('tan(', 'math.tan(')
                
            # Replace function names with math module functions
            expression = expression.replace('asin(', 'math.asin(')
            expression = expression.replace('acos(', 'math.acos(')
            expression = expression.replace('atan(', 'math.atan(')
            expression = expression.replace('log10(', 'math.log10(')
            expression = expression.replace('ln(', 'math.log(')
            expression = expression.replace('sinh(', 'math.sinh(')
            expression = expression.replace('cosh(', 'math.cosh(')
            expression = expression.replace('tanh(', 'math.tanh(')
            expression = expression.replace('sqrt(', 'math.sqrt(')
            expression = expression.replace('pi', 'math.pi')
            expression = expression.replace('e', 'math.e')
            
            # Handle factorial (simplified - only for integers)
            if 'fact(' in expression:
                parts = expression.split('fact(')
                if len(parts) == 2:
                    num_str = parts[0].strip()
                    if num_str and num_str.replace('.', '').replace('-', '').isdigit():
                        num = float(num_str)
                        if num >= 0 and num.is_integer():
                            fact_result = math.factorial(int(num))
                            expression = f"{parts[0]}{fact_result}"
            
            # Handle inverse functions (1/x)
            if 'inv(' in expression:
                parts = expression.split('inv(')
                if len(parts) == 2:
                    num_str = parts[0].strip()
                    if num_str and num_str.replace('.', '').replace('-', '').isdigit():
                        num = float(num_str)
                        if num != 0:
                            inv_result = 1 / num
                            expression = f"{parts[0]}{inv_result}"
            
            # Handle exp(x)
            if 'exp(' in expression:
                parts = expression.split('exp(')
                if len(parts) == 2:
                    num_str = parts[1].strip()
                    if num_str and num_str.replace('.', '').replace('-', '').isdigit():
                        num = float(num_str)
                        exp_result = math.exp(num)
                        expression = f"{parts[0]}{exp_result}"
            
            # Handle abs(x)
            if 'abs(' in expression:
                parts = expression.split('abs(')
                if len(parts) == 2:
                    num_str = parts[1].strip()
                    if num_str and num_str.replace('.', '').replace('-', '').isdigit():
                        num = float(num_str)
                        abs_result = abs(num)
                        expression = f"{parts[0]}{abs_result}"
            
            # Handle cbrt (cube root)
            if 'cbrt(' in expression:
                parts = expression.split('cbrt(')
                if len(parts) == 2:
                    num_str = parts[1].strip()
                    if num_str and num_str.replace('.', '').replace('-', '').isdigit():
                        num = float(num_str)
                        cbrt_result = math.pow(num, 1/3)
                        expression = f"{parts[0]}{cbrt_result}"
            
            # Handle rand()
            if 'rand()' in expression:
                import random
                rand_result = random.random()
                expression = expression.replace('rand()', str(rand_result))
            
            # Handle Ans (use last result)
            if 'ans' in expression:
                ans_value = self.last_result
                expression = expression.replace('ans', str(ans_value))
            
            # Evaluate the expression
            result = eval(expression)
            
            # Store result for Ans button
            self.last_result = result
            
            # Display result with proper formatting
            formatted_result = f"{result:.10g}"
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, formatted_result)
            
            # Add to history
            self.add_to_history(f"{self.display.get() if 'ans' not in expression else expression} = {formatted_result}")
            
        except ZeroDivisionError:
            messagebox.showerror("Error", "Cannot divide by zero")
        except ValueError as e:
            messagebox.showerror("Error", f"Invalid input: {str(e)}")
        except SyntaxError as e:
            messagebox.showerror("Error", f"Syntax error: {str(e)}")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")
            
    def add_to_history(self, text):
        self.history_text.insert(tk.END, text + '\n')
        self.history_text.see(tk.END)
        
    def memory_clear(self):
        self.memory = 0
        self.memory_label.config(text="M: 0", bg='#f5f5f5')
        messagebox.showinfo("Memory", "Memory cleared")
        
    def memory_recall(self):
        self.display.delete(0, tk.END)
        self.display.insert(tk.END, str(self.memory))
        
    def memory_add(self):
        try:
            current = float(self.display.get())
            self.memory += current
            self.memory_label.config(text=f"M: {self.memory:.2f}", bg='#e8f5e9')
            messagebox.showinfo("Memory", f"Memory: {self.memory:.2f}")
        except ValueError:
            messagebox.showerror("Error", "Invalid input for memory")
            
    def memory_subtract(self):
        try:
            current = float(self.display.get())
            self.memory -= current
            self.memory_label.config(text=f"M: {self.memory:.2f}", bg='#e8f5e9')
            messagebox.showinfo("Memory", f"Memory: {self.memory:.2f}")
        except ValueError:
            messagebox.showerror("Error", "Invalid input for memory")
            
    def on_key_press(self, event):
        key = event.char
        
        # Map keyboard keys to calculator functions
        key_mapping = {
            'c': self.clear,
            'd': self.delete,
            '7': lambda: self.append('7'),
            '8': lambda: self.append('8'),
            '9': lambda: self.append('9'),
            '/': lambda: self.append('/'),
            '*': lambda: self.append('*'),
            '4': lambda: self.append('4'),
            '5': lambda: self.append('5'),
            '6': lambda: self.append('6'),
            '-': lambda: self.append('-'),
            '+': lambda: self.append('+'),
            '1': lambda: self.append('1'),
            '2': lambda: self.append('2'),
            '3': lambda: self.append('3'),
            '=': self.calculate,
            '0': lambda: self.append('0'),
            '.': lambda: self.append('.'),
            'p': lambda: self.append('pi'),
            'e': lambda: self.append('e'),
            'a': lambda: self.append('ans'),
            '^': lambda: self.append('^'),
            '!': lambda: self.append('fact('),
            's': lambda: self.append('sin('),
            'c': lambda: self.append('cos('),
            't': lambda: self.append('tan('),
            'l': lambda: self.append('log10('),
            'n': lambda: self.append('ln('),
            'r': lambda: self.append('sqrt('),
            'x': lambda: self.append('exp('),
            'h': lambda: self.append('sinh('),
            'i': lambda: self.append('cosh('),
            'j': lambda: self.append('tanh('),
            '(': lambda: self.append('('),
            ')': lambda: self.append(')'),
        }
        
        if key in key_mapping:
            key_mapping[key]()
            
    def toggle_theme(self):
        # Toggle between light and dark theme
        if self.root.cget('bg') == '#f5f5f5':
            self.root.config(bg='#1e1e1e')
            self.display.config(bg='#2d2d2d', fg='white')
            self.history_text.config(bg='#2d2d2d', fg='white')
        else:
            self.root.config(bg='#f5f5f5')
            self.display.config(bg='#ffffff', fg='black')
            self.history_text.config(bg='#f5f5f5', fg='black')

if __name__ == '__main__':
    root = tk.Tk()
    app = ScientificCalculator(root)
    root.mainloop()
