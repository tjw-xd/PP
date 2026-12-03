import tkinter as tk
from tkinter import messagebox, ttk
import math

class ScientificCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Scientific Calculator")
        self.root.geometry("500x700")
        self.root.resizable(False, False)
        
        # Initialize variables
        self.last_result = None
        self.memory = 0
        
        # Create display frame with history panel
        self.display_frame = tk.Frame(root)
        self.display_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # History panel
        self.history_frame = tk.LabelFrame(self.display_frame, text="Calculation History", font=('Arial', 12))
        self.history_frame.pack(fill=tk.X, pady=(0, 5))
        self.history_text = tk.Text(self.history_frame, height=6, font=('Courier', 10), bg='#f5f5f5')
        self.history_text.pack(fill=tk.BOTH, expand=True)
        
        # Main display
        self.display = tk.Entry(self.display_frame, font=('Arial', 24), justify='right')
        self.display.grid(row=0, column=0, columnspan=6, sticky='ew', padx=5, pady=5)
        
        # Create buttons frame
        self.buttons_frame = tk.Frame(root)
        self.buttons_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Define button layout
        self.create_buttons()
        
        # Add keyboard support
        self.root.bind('<Key>', self.on_key_press)
        
    def create_buttons(self):
        # Button configuration with enhanced scientific functions
        btn_config = {
            # Row 0 - Clear, Delete, Inverse Trig, Hyperbolic
            'C': {'row': 0, 'col': 0, 'text': 'C', 'command': self.clear},
            'DEL': {'row': 0, 'col': 1, 'text': 'DEL', 'command': self.delete},
            'asin': {'row': 0, 'col': 2, 'text': 'sin⁻¹', 'command': lambda: self.append('asin(')},
            'acos': {'row': 0, 'col': 3, 'text': 'cos⁻¹', 'command': lambda: self.append('acos(')},
            'atan': {'row': 0, 'col': 4, 'text': 'tan⁻¹', 'command': lambda: self.append('atan(')},
            
            # Row 1 - Log functions, Hyperbolic, Power
            'log2': {'row': 1, 'col': 0, 'text': 'log₂', 'command': lambda: self.append('log2(')},
            'ln': {'row': 1, 'col': 1, 'text': 'ln', 'command': lambda: self.append('ln(')},
            'sinh': {'row': 1, 'col': 2, 'text': 'sinh', 'command': lambda: self.append('sinh(')},
            'cosh': {'row': 1, 'col': 3, 'text': 'cosh', 'command': lambda: self.append('cosh(')},
            'tanh': {'row': 1, 'col': 4, 'text': 'tanh', 'command': lambda: self.append('tanh(')},
            
            # Row 2 - Numbers and operators
            '7': {'row': 2, 'col': 0, 'text': '7', 'command': lambda: self.append('7')},
            '8': {'row': 2, 'col': 1, 'text': '8', 'command': lambda: self.append('8')},
            '9': {'row': 2, 'col': 2, 'text': '9', 'command': lambda: self.append('9')},
            '/': {'row': 2, 'col': 3, 'text': '/', 'command': lambda: self.append('/')},
            '*': {'row': 2, 'col': 4, 'text': '*', 'command': lambda: self.append('*')},
            
            # Row 3 - Numbers and operators
            '4': {'row': 3, 'col': 0, 'text': '4', 'command': lambda: self.append('4')},
            '5': {'row': 3, 'col': 1, 'text': '5', 'command': lambda: self.append('5')},
            '6': {'row': 3, 'col': 2, 'text': '6', 'command': lambda: self.append('6')},
            '-': {'row': 3, 'col': 3, 'text': '-', 'command': lambda: self.append('-')},
            '+': {'row': 3, 'col': 4, 'text': '+', 'command': lambda: self.append('+')},
            
            # Row 4 - Numbers and operators
            '1': {'row': 4, 'col': 0, 'text': '1', 'command': lambda: self.append('1')},
            '2': {'row': 4, 'col': 1, 'text': '2', 'command': lambda: self.append('2')},
            '3': {'row': 4, 'col': 2, 'text': '3', 'command': lambda: self.append('3')},
            '=': {'row': 4, 'col': 3, 'text': '=', 'command': self.calculate},
            
            # Row 5 - Special functions and constants
            '0': {'row': 5, 'col': 0, 'text': '0', 'command': lambda: self.append('0')},
            '.': {'row': 5, 'col': 1, 'text': '.', 'command': lambda: self.append('.')},
            'π': {'row': 5, 'col': 2, 'text': 'π', 'command': lambda: self.append('pi')},
            'e': {'row': 5, 'col': 3, 'text': 'e', 'command': lambda: self.append('e')},
            'Ans': {'row': 5, 'col': 4, 'text': 'Ans', 'command': lambda: self.append('ans')},
            
            # Row 6 - Memory functions and additional scientific
            'MC': {'row': 6, 'col': 0, 'text': 'MC', 'command': self.memory_clear},
            'MR': {'row': 6, 'col': 1, 'text': 'MR', 'command': self.memory_recall},
            'M+': {'row': 6, 'col': 2, 'text': 'M+', 'command': self.memory_add},
            'M-': {'row': 6, 'col': 3, 'text': 'M-', 'command': self.memory_subtract},
            'exp': {'row': 6, 'col': 4, 'text': 'eˣ', 'command': lambda: self.append('exp(')},
            
            # Row 7 - Additional scientific functions
            'abs': {'row': 7, 'col': 0, 'text': '|x|', 'command': lambda: self.append('abs(')},
            '√': {'row': 7, 'col': 1, 'text': '√', 'command': lambda: self.append('sqrt(')},
            '^': {'row': 7, 'col': 2, 'text': '^', 'command': lambda: self.append('^')},
            '!': {'row': 7, 'col': 3, 'text': '!', 'command': lambda: self.append('fact(')},
            '1/x': {'row': 7, 'col': 4, 'text': '1/x', 'command': lambda: self.append('inv(')},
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
        
        # Add equals button spanning two columns
        tk.Button(
            self.buttons_frame,
            text='=',
            font=('Arial', 14),
            width=5,
            height=2,
            command=self.calculate,
            bg='#ff6b6b'
        ).grid(row=4, column=3, padx=3, pady=3)
        
    def append(self, value):
        self.display.insert(tk.END, value)
        
    def clear(self):
        self.display.delete(0, tk.END)
        
    def delete(self):
        current = self.display.get()
        self.display.delete(0, tk.END)
        self.display.insert(tk.END, current[:-1])
        
    def calculate(self):
        try:
            expression = self.display.get()
            
            # Replace visual operators with Python operators
            expression = expression.replace('^', '**')
            expression = expression.replace('sin(', 'math.sin(math.radians(')
            expression = expression.replace('cos(', 'math.cos(math.radians(')
            expression = expression.replace('tan(', 'math.tan(math.radians(')
            expression = expression.replace('asin(', 'math.asin(')
            expression = expression.replace('acos(', 'math.acos(')
            expression = expression.replace('atan(', 'math.atan(')
            expression = expression.replace('log2(', 'math.log2(')
            expression = expression.replace('ln(', 'math.log(')
            expression = expression.replace('sqrt(', 'math.sqrt(')
            expression = expression.replace('sinh(', 'math.sinh(')
            expression = expression.replace('cosh(', 'math.cosh(')
            expression = expression.replace('tanh(', 'math.tanh(')
            expression = expression.replace('pi', 'math.pi')
            expression = expression.replace('e', 'math.e')
            
            # Handle factorial (simplified - only for integers)
            if 'fact(' in expression:
                parts = expression.split('fact(')
                if len(parts) == 2:
                    num_str = parts[0].strip()
                    if num_str and num_str.replace('.', '').isdigit():
                        num = float(num_str)
                        if num >= 0 and num.is_integer():
                            fact_result = math.factorial(int(num))
                            expression = f"{parts[0]}{fact_result}"
            
            # Handle inverse functions (1/x)
            if 'inv(' in expression:
                parts = expression.split('inv(')
                if len(parts) == 2:
                    num_str = parts[0].strip()
                    if num_str and num_str.replace('.', '').isdigit():
                        num = float(num_str)
                        if num != 0:
                            inv_result = 1 / num
                            expression = f"{parts[0]}{inv_result}"
            
            # Handle exp(x)
            if 'exp(' in expression:
                parts = expression.split('exp(')
                if len(parts) == 2:
                    num_str = parts[1].strip()
                    if num_str and num_str.replace('.', '').isdigit():
                        num = float(num_str)
                        exp_result = math.exp(num)
                        expression = f"{parts[0]}{exp_result}"
            
            # Handle abs(x)
            if 'abs(' in expression:
                parts = expression.split('abs(')
                if len(parts) == 2:
                    num_str = parts[1].strip()
                    if num_str and num_str.replace('.', '').isdigit():
                        num = float(num_str)
                        abs_result = abs(num)
                        expression = f"{parts[0]}{abs_result}"
            
            # Handle Ans (use last result)
            if 'ans' in expression:
                ans_value = self.last_result
                expression = expression.replace('ans', str(ans_value))
            
            # Evaluate the expression
            result = eval(expression)
            
            # Store result for Ans button
            self.last_result = result
            
            # Display result
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, str(result))
            
            # Add to history
            self.add_to_history(f"{self.display.get() if 'ans' not in expression else expression} = {result}")
            
        except ZeroDivisionError:
            messagebox.showerror("Error", "Cannot divide by zero")
        except ValueError as e:
            messagebox.showerror("Error", f"Invalid input: {str(e)}")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")
            
    def add_to_history(self, text):
        self.history_text.insert(tk.END, text + '\n')
        self.history_text.see(tk.END)
        
    def memory_clear(self):
        self.memory = 0
        messagebox.showinfo("Memory", "Memory cleared")
        
    def memory_recall(self):
        self.display.delete(0, tk.END)
        self.display.insert(tk.END, str(self.memory))
        
    def memory_add(self):
        try:
            current = float(self.display.get())
            self.memory += current
            messagebox.showinfo("Memory", f"Memory: {self.memory}")
        except ValueError:
            messagebox.showerror("Error", "Invalid input for memory")
            
    def memory_subtract(self):
        try:
            current = float(self.display.get())
            self.memory -= current
            messagebox.showinfo("Memory", f"Memory: {self.memory}")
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
            'l': lambda: self.append('log('),
            'n': lambda: self.append('ln('),
            'r': lambda: self.append('sqrt('),
            'x': lambda: self.append('exp('),
            'h': lambda: self.append('sinh('),
            'i': lambda: self.append('cosh('),
            'j': lambda: self.append('tanh('),
        }
        
        if key in key_mapping:
            key_mapping[key]()
            
    def toggle_theme(self):
        # Toggle between light and dark theme
        if hasattr(self.root, 'bg_color'):
            self.root.config(bg=self.root.cget('bg'))
        else:
            self.root.config(bg='#f5f5f5')

if __name__ == '__main__':
    root = tk.Tk()
    app = ScientificCalculator(root)
    root.mainloop()
