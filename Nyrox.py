import argparse
import os
import re
from Modules.Types import *
from Modules.Eval import nyrox_eval

nyrox_memory = {}

parser = argparse.ArgumentParser()

parser.add_argument("nyr_file")

args = parser.parse_args()

def mem_block(var_id, var_value, var_type):
    nyrox_memory[var_id] = {
        "value": var_value,
        "type": var_type
    }

def resolve_vars(expr):
    pattern = r"\$([a-zA-Z_][a-zA-Z0-9_]*)"
    matches = re.findall(pattern, expr)

    for var in matches:
        if var in nyrox_memory:
            value = nyrox_memory[var]["value"]
            expr = expr.replace(f"${var}", str(value))
        else:
            print(f"UNDEFINED_VAR_ERROR: {var}")
            return None
    return expr


def tokenize(line):
    token = []
    nyr_parts = line.strip().split()
    #print(nyr_parts)
    if not nyr_parts:
        return None

    cmd = nyr_parts[0]
    #print(cmd)

    if cmd == "set":
        token.append(cmd)
        token.append(line.split("set", 1)[1].strip())
        return token

    elif cmd == "type":
        token.append(cmd)
        if "$" in line.split("type", 1)[1].strip():
            token.append(line.split("type", 1)[1].strip())
            return token

    elif line.startswith("emit"):
        token.append("emit")

        idx1 = line.find("(")
        idx2 = line.find(")", idx1 + len("("))

        if idx1 != -1 and idx2 != -1:
            res = line[idx1 + len("("):idx2]
            #print(res)
            token.append(res)
        return token

    else:
       print("KEYWORD_ERROR")


    return None


def interpreter(lines):
    for line in lines:
        token = tokenize(line)
        if token:
            cmd = token[0]
            arg = token[1]

            if cmd == "set":
                value_id = arg.split("=", 1)[0].strip()
                value = arg.split("=", 1)[1].strip(" ")
                #var_type = types(value)
                resolved_expr = resolve_vars(value)
                if resolved_expr is None:
                    continue

                evaluated = nyrox_eval(resolved_expr)
                var_type = types(str(evaluated))
                #print(evaluated)
                mem_block(value_id, evaluated, var_type)
                #mem_block(value_id, value, var_type)
                #exec(f"{value_id} = {value}", nyrox_memory)
                #print(f"{nyrox_memory[value_id]}")

            if cmd == "type":
                value_id = arg.strip("$ ")
                if value_id in nyrox_memory:
                    #print(nyrox_memory[value_id])
                    print(f"{value_id} >>> Type({nyrox_memory[value_id]["type"]})")

            if cmd == "emit":
                if arg.startswith('"') and arg.endswith('"') or arg.startswith("'") and arg.endswith("'"):
                    print(arg[1:-1])

                elif arg.startswith("$"):
                    var_value = nyrox_memory[arg.strip("$ ")]["value"]
                    exec(f"print({var_value})", nyrox_memory)



    """Debugging"""
    #exec(f"print(var3)", nyrox_memory)
    #print(nyrox_memory)



if __name__ == '__main__':
    if os.path.exists(args.nyr_file):
        with open(args.nyr_file) as file:
            sc = file.read()
            sclines = sc.splitlines()
            interpreter(sclines)
    else:
        print("Error")