import tkinter as tk
from tkinter import messagebox, ttk
import math

class ScientificCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Scientific Calculator")
        self.root.geometry("450x600")
        self.root.resizable(False, False)
        
        # Create display
        self.display_frame = tk.Frame(root)
        self.display_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.display = tk.Entry(self.display_frame, font=('Arial', 24), justify='right')
        self.display.grid(row=0, column=0, columnspan=5, sticky='ew', padx=5, pady=5)
        
        # Create buttons frame
        self.buttons_frame = tk.Frame(root)
        self.buttons_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Define button layout
        self.create_buttons()
        
    def create_buttons(self):
        # Button configuration
        btn_config = {
            'C': {'row': 0, 'col': 0, 'text': 'C', 'command': self.clear},
            'DEL': {'row': 0, 'col': 1, 'text': 'DEL', 'command': self.delete},
            'sin': {'row': 0, 'col': 2, 'text': 'sin', 'command': lambda: self.append('sin(')},
            'cos': {'row': 0, 'col': 3, 'text': 'cos', 'command': lambda: self.append('cos(')},
            'tan': {'row': 0, 'col': 4, 'text': 'tan', 'command': lambda: self.append('tan(')},
            
            'log': {'row': 1, 'col': 0, 'text': 'log', 'command': lambda: self.append('log(')},
            'ln': {'row': 1, 'col': 1, 'text': 'ln', 'command': lambda: self.append('ln(')},
            '√': {'row': 1, 'col': 2, 'text': '√', 'command': lambda: self.append('sqrt(')},
            '^': {'row': 1, 'col': 3, 'text': '^', 'command': lambda: self.append('^')},
            '!': {'row': 1, 'col': 4, 'text': '!', 'command': lambda: self.append('fact(')},
            
            '7': {'row': 2, 'col': 0, 'text': '7', 'command': lambda: self.append('7')},
            '8': {'row': 2, 'col': 1, 'text': '8', 'command': lambda: self.append('8')},
            '9': {'row': 2, 'col': 2, 'text': '9', 'command': lambda: self.append('9')},
            '/': {'row': 2, 'col': 3, 'text': '/', 'command': lambda: self.append('/')},
            '*': {'row': 2, 'col': 4, 'text': '*', 'command': lambda: self.append('*')},
            
            '4': {'row': 3, 'col': 0, 'text': '4', 'command': lambda: self.append('4')},
            '5': {'row': 3, 'col': 1, 'text': '5', 'command': lambda: self.append('5')},
            '6': {'row': 3, 'col': 2, 'text': '6', 'command': lambda: self.append('6')},
            '-': {'row': 3, 'col': 3, 'text': '-', 'command': lambda: self.append('-')},
            '+': {'row': 3, 'col': 4, 'text': '+', 'command': lambda: self.append('+')},
            
            '1': {'row': 4, 'col': 0, 'text': '1', 'command': lambda: self.append('1')},
            '2': {'row': 4, 'col': 1, 'text': '2', 'command': lambda: self.append('2')},
            '3': {'row': 4, 'col': 2, 'text': '3', 'command': lambda: self.append('3')},
            '=': {'row': 4, 'col': 3, 'text': '=', 'command': self.calculate},
            
            '0': {'row': 5, 'col': 0, 'text': '0', 'command': lambda: self.append('0')},
            '.': {'row': 5, 'col': 1, 'text': '.', 'command': lambda: self.append('.')},
            'π': {'row': 5, 'col': 2, 'text': 'π', 'command': lambda: self.append('pi')},
            'e': {'row': 5, 'col': 3, 'text': 'e', 'command': lambda: self.append('e')},
            'Ans': {'row': 5, 'col': 4, 'text': 'Ans', 'command': lambda: self.append('ans')},
        }
        
        # Create buttons
        for key, config in btn_config.items():
            tk.Button(
                self.buttons_frame,
                text=config['text'],
                font=('Arial', 14),
                width=5,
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
            command=self.calculate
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
            expression = expression.replace('log(', 'math.log10(')
            expression = expression.replace('ln(', 'math.log(')
            expression = expression.replace('sqrt(', 'math.sqrt(')
            expression = expression.replace('pi', 'math.pi')
            expression = expression.replace('e', 'math.e')
            
            # Handle factorial (simplified - only for integers)
            if 'fact(' in expression:
                # Find the number before fact(
                parts = expression.split('fact(')
                if len(parts) == 2:
                    num_str = parts[0].strip()
                    if num_str and num_str.replace('.', '').isdigit():
                        num = float(num_str)
                        if num >= 0 and num.is_integer():
                            fact_result = math.factorial(int(num))
                            expression = f"{parts[0]}{fact_result}"
            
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
            
        except ZeroDivisionError:
            messagebox.showerror("Error", "Cannot divide by zero")
        except ValueError as e:
            messagebox.showerror("Error", f"Invalid input: {str(e)}")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")

if __name__ == '__main__':
    root = tk.Tk()
    app = ScientificCalculator(root)
    root.mainloop()
