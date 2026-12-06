"""Generate just the pinned triplet-even projection's radial expressions.

Do not distribute the generated translation. Fixed-form lines refer to the
digest in sources.py. This is independent of the Fortran ABI, matrix
assembly and operator-basis projection used in the forward calculation.
"""
import ast
import re
from sources import AV_SHA, require, sha


def expression(text):
    def visit(node):
        if isinstance(node, ast.Name):
            return node.id
        if isinstance(node, ast.Constant):
            literal = ast.get_source_segment(text, node)
            return f'decimal("{literal}")'
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return f"(-{visit(node.operand)})"
        if isinstance(node, ast.BinOp):
            a = visit(node.left)
            if isinstance(node.op, ast.Pow):
                n = ast.literal_eval(node.right)
                require(type(n) is int and 0 < n <= 5, "unsupported power")
                return f"power({a},{n})"
            op = {ast.Add: "+", ast.Sub: "-", ast.Mult: "*", ast.Div: "/"}[type(node.op)]
            return f"({a}{op}{visit(node.right)})"
        if isinstance(node, ast.Call) and node.func.id == "exp" and len(node.args) == 1:
            return f"exponential({visit(node.args[0])})"
        raise ValueError(f"unsupported Fortran expression: {text}")
    return visit(ast.parse(text, mode="eval").body)


def generate(raw):
    require(len(raw) == 19939 and sha(raw) == AV_SHA, "wrong source for interval projection")
    lines = raw.decode("ascii").splitlines()
    # All four frozen grids have r>=.005, above both small-r cutoffs.
    ranges = [(529, 529), (531, 534), (541, 543), (231, 241), (249, 255),
              (257, 270), (282, 286), (473, 474), (477, 477), (479, 479),
              (487, 488), (492, 493), (501, 501), (504, 504), (507, 507), (510, 510)]
    statements, declared = [], set()
    for start, end in ranges:
        for line in lines[start-1:end]:
            name, rhs = line[6:].strip().split("=", 1)
            name = re.sub(r"vem\((\d+)\)", r"em\1", name)
            require(name.isidentifier(), "unexpected fixed-form assignment")
            statements.append(("" if name in declared else "I ") + name + "=" + expression(rhs.strip()) + ";")
            declared.add(name)
    # At s=1,t=0,t1z=-t2z, spin and isospin contraction of lines
    # 348–374 gives p10,pt0,pls0,pl210,pls20 exactly. Charge-dependent
    # t12 and t1z+t2z terms vanish. Lines 140–143 select the four EM terms.
    return "\n".join(statements) + """
I central=p10+em5+em8, tensor=pt0+em11, spin_orbit=pls0+em14;
I k=hc*hc/(2*mr), step=k/(h*h);
return {2*step+central, 2*step+6*k/(r*r)+central-2*tensor-3*spin_orbit+6*pl210+9*pls20,
        root(8)*tensor, -step};
"""
