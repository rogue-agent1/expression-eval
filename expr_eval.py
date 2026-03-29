import argparse, math, re, operator

OPS = {"+": operator.add, "-": operator.sub, "*": operator.mul, "/": operator.truediv,
       "**": operator.pow, "%": operator.mod, "//": operator.floordiv}
FUNCS = {"sin": math.sin, "cos": math.cos, "tan": math.tan, "sqrt": math.sqrt,
         "log": math.log, "log2": math.log2, "log10": math.log10, "abs": abs,
         "ceil": math.ceil, "floor": math.floor, "exp": math.exp,
         "pi": lambda: math.pi, "e": lambda: math.e}

def safe_eval(expr):
    """Evaluate using Python's ast for safety"""
    import ast
    # Allow only safe operations
    allowed = {ast.Expression, ast.BinOp, ast.UnaryOp, ast.Constant, ast.Call, ast.Name, ast.Load,
               ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Pow, ast.Mod, ast.FloorDiv, ast.USub}
    tree = ast.parse(expr, mode="eval")
    for node in ast.walk(tree):
        if type(node) not in allowed:
            raise ValueError(f"Disallowed: {type(node).__name__}")
    safe_ns = {"__builtins__": {}}
    safe_ns.update({k: v for k, v in FUNCS.items()})
    safe_ns.update({"pi": math.pi, "e": math.e, "tau": math.tau, "inf": math.inf})
    return eval(compile(tree, "<expr>", "eval"), safe_ns)

def main():
    p = argparse.ArgumentParser(description="Math expression evaluator")
    p.add_argument("expr", nargs="+")
    p.add_argument("--hex", action="store_true")
    p.add_argument("--bin", action="store_true")
    args = p.parse_args()
    expr = " ".join(args.expr)
    result = safe_eval(expr)
    if args.hex: print(hex(int(result)))
    elif args.bin: print(bin(int(result)))
    else: print(result)

if __name__ == "__main__":
    main()
