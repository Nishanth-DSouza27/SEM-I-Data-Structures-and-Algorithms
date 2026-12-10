"""
Module: ds/expression_stack.py
Concept: Stack-Based Expression Conversion & Evaluation for Budget Calculator (CLO1)

Infix Expression: Operators are written between operands, e.g., (venue + catering * 2) - discount
Postfix (Reverse Polish) Expression: Operators follow their operands, e.g., venue catering 2 * + discount -

Why Postfix?
Computers evaluate postfix expressions naturally using a stack because:
1. No parentheses are needed to enforce operator precedence.
2. It can be evaluated in a single linear O(n) pass.

This module implements:
1. `ArrayStack`: A custom stack class implemented using a Python list.
2. `BudgetExpressionEvaluator`: 
   - Tokenizes mathematical and variable expressions.
   - Converts Infix to Postfix using the Shunting-Yard Algorithm.
   - Evaluates the Postfix expression using an operand stack.
   - Captures every step of both processes into detailed trace tables for display.

Time Complexities:
- Infix to Postfix conversion: O(n) where n is the number of tokens.
- Postfix evaluation: O(n).
Space Complexity: O(n) for stack and output buffers.
"""

import re


class ArrayStack:
    """
    Custom List-Based Stack class for expression handling.
    """
    def __init__(self):
        self._items = []

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("Pop from empty stack.")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self._items[-1]

    def get_elements(self):
        """Return a copy of items from bottom to top."""
        return list(self._items)

    def __str__(self):
        return str(self._items)


class BudgetExpressionEvaluator:
    """
    Handles infix-to-postfix translation and evaluation with full execution tracing.
    """

    # Default preset variable values for wedding budget items
    DEFAULT_VARIABLES = {
        'venue': 5000.0,
        'catering': 1200.0,
        'decor': 2500.0,
        'photography': 1800.0,
        'music': 800.0,
        'invitations': 400.0,
        'transport': 600.0,
        'discount': 500.0,
        'tax': 350.0
    }

    OPERATOR_PRECEDENCE = {
        '+': 1,
        '-': 1,
        '*': 2,
        '/': 2,
        '^': 3
    }

    @staticmethod
    def tokenize(expression):
        """
        Split expression into recognized tokens: variables, numbers, operators, parens.
        """
        # Matches decimal/integer numbers, words (variables), or single-character operators
        token_pattern = r'\d+(?:\.\d+)?|[a-zA-Z_]\w*|[\+\-\*\/\^\(\)]'
        tokens = re.findall(token_pattern, expression)
        return tokens

    @classmethod
    def infix_to_postfix(cls, expression):
        """
        Convert infix expression to postfix notation using Shunting-Yard algorithm.
        Generates step-by-step trace dictionary for educational display.
        
        :param expression: String containing infix math expression
        :return: (postfix_tokens, steps_trace, error_message)
        """
        tokens = cls.tokenize(expression)
        if not tokens:
            return [], [], "Expression is empty."

        stack = ArrayStack()
        postfix = []
        steps = []
        step_num = 1

        for token in tokens:
            action = ""
            token_type = ""

            # 1. Operands: numbers or variable names
            if re.match(r'^\d+(\.\d+)?$', token) or re.match(r'^[a-zA-Z_]\w*$', token):
                token_type = "Operand"
                postfix.append(token)
                action = f"Add operand '{token}' directly to postfix output."

            # 2. Left Parenthesis '('
            elif token == '(':
                token_type = "Left Paren"
                stack.push(token)
                action = "Push '(' onto operator stack."

            # 3. Right Parenthesis ')'
            elif token == ')':
                token_type = "Right Paren"
                action = "Encountered ')': Pop operators from stack to output until matching '(' is found."
                found_match = False
                while not stack.is_empty():
                    top = stack.pop()
                    if top == '(':
                        found_match = True
                        break
                    postfix.append(top)
                if not found_match:
                    return [], steps, "Syntax Error: Mismatched parentheses in expression."

            # 4. Operators: +, -, *, /, ^
            elif token in cls.OPERATOR_PRECEDENCE:
                token_type = "Operator"
                curr_prec = cls.OPERATOR_PRECEDENCE[token]
                popped_ops = []

                # While operator on stack has greater or equal precedence (and not '(')
                while not stack.is_empty() and stack.peek() != '(':
                    top = stack.peek()
                    top_prec = cls.OPERATOR_PRECEDENCE.get(top, 0)
                    
                    # Exponentiation (^) is right-associative; others are left-associative
                    if (token != '^' and top_prec >= curr_prec) or (token == '^' and top_prec > curr_prec):
                        stack.pop()
                        postfix.append(top)
                        popped_ops.append(top)
                    else:
                        break

                stack.push(token)
                if popped_ops:
                    action = f"Popped higher/equal precedence operator(s) {popped_ops} to output, then pushed '{token}' to stack."
                else:
                    action = f"Pushed operator '{token}' (precedence {curr_prec}) to stack."

            else:
                return [], steps, f"Syntax Error: Unrecognized symbol '{token}'."

            # Record step state
            steps.append({
                'step': step_num,
                'token': token,
                'token_type': token_type,
                'action': action,
                'stack': str(stack.get_elements()),
                'output': " ".join(postfix)
            })
            step_num += 1

        # Pop any remaining operators on the stack
        while not stack.is_empty():
            top = stack.pop()
            if top == '(':
                return [], steps, "Syntax Error: Unclosed '(' in expression."
            postfix.append(top)
            steps.append({
                'step': step_num,
                'token': 'End-of-Input',
                'token_type': 'Stack Flush',
                'action': f"Pop remaining operator '{top}' to output.",
                'stack': str(stack.get_elements()),
                'output': " ".join(postfix)
            })
            step_num += 1

        return postfix, steps, None

    @classmethod
    def evaluate_postfix(cls, postfix_tokens, user_variables=None):
        """
        Evaluate a postfix expression using an operand stack.
        Generates step-by-step evaluation trace.
        
        :param postfix_tokens: List of tokens in postfix order
        :param user_variables: Dictionary of variable name -> float value
        :return: (result_value, eval_steps, error_message)
        """
        if not postfix_tokens:
            return 0.0, [], "No postfix tokens to evaluate."

        var_map = dict(cls.DEFAULT_VARIABLES)
        if user_variables:
            for k, v in user_variables.items():
                try:
                    var_map[k.lower()] = float(v)
                except (ValueError, TypeError):
                    pass

        stack = ArrayStack()
        steps = []
        step_num = 1

        for token in postfix_tokens:
            # Check if token is a number
            if re.match(r'^\d+(\.\d+)?$', token):
                val = float(token)
                stack.push(val)
                steps.append({
                    'step': step_num,
                    'token': token,
                    'action': f"Push numeric constant {val} onto operand stack.",
                    'stack': [round(x, 2) for x in stack.get_elements()]
                })
            # Check if token is a variable name
            elif re.match(r'^[a-zA-Z_]\w*$', token):
                token_lower = token.lower()
                if token_lower in var_map:
                    val = float(var_map[token_lower])
                    stack.push(val)
                    steps.append({
                        'step': step_num,
                        'token': token,
                        'action': f"Resolved variable '{token}' = {val}. Push {val} to operand stack.",
                        'stack': [round(x, 2) for x in stack.get_elements()]
                    })
                else:
                    return None, steps, f"Undefined variable '{token}'. Please define a value for it."
            # Check if token is an operator
            elif token in cls.OPERATOR_PRECEDENCE:
                if stack.size() < 2:
                    return None, steps, f"Evaluation Error: Insufficient operands for operator '{token}'."
                
                b = stack.pop()
                a = stack.pop()
                res = 0.0

                if token == '+':
                    res = a + b
                elif token == '-':
                    res = a - b
                elif token == '*':
                    res = a * b
                elif token == '/':
                    if b == 0:
                        return None, steps, "Math Error: Division by zero."
                    res = a / b
                elif token == '^':
                    res = a ** b

                stack.push(res)
                steps.append({
                    'step': step_num,
                    'token': token,
                    'action': f"Popped {round(a, 2)} and {round(b, 2)}, calculated {round(a, 2)} {token} {round(b, 2)} = {round(res, 2)}, pushed result.",
                    'stack': [round(x, 2) for x in stack.get_elements()]
                })
            else:
                return None, steps, f"Unexpected token '{token}' during evaluation."

            step_num += 1

        if stack.size() != 1:
            return None, steps, "Evaluation Error: Malformed expression syntax."

        final_result = round(stack.pop(), 2)
        return final_result, steps, None
