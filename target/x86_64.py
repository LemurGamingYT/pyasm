from subprocess import run
from pathlib import Path

from target import Target
from ir import (
    Program, Node, Block, Section, Label, Global, Extern, DefineString, StringLength, Value,
    RegisterName, Push, Call, Move, Add
)


INDENT_INCREMENT = 2

class X86_64Target(Target):
    def __init__(self):
        self._src = []
        self._indent_level = 0
    
    def compile_to_str(self, node: Node):
        return self.compile(node)

    def compile_to_exe(self, node: Node):
        asm = self.compile_to_str(node)
        output_path = Path('output.asm')
        output_path.write_text(asm)
        
        obj_path = 'output.obj'
        run(f'nasm -f win32 {output_path.as_posix()} -o {obj_path}', shell=True)
        run(f'ld {obj_path}', shell=True)
    
    @property
    def indent_str(self):
        return ' ' * (self._indent_level * INDENT_INCREMENT)
    
    def indent(self):
        self._indent_level += 1
    
    def dedent(self):
        self._indent_level -= 1

    def compile_Program(self, node: Program):
        for n in node.nodes:
            self.compile(n)
        
        return '\n'.join(self._src)
    
    def compile_Block(self, node: Block):
        self.indent()
        for n in node.nodes:
            self.compile(n)
        
        self._src.append('')
        self.dedent()
    
    def compile_Section(self, node: Section):
        self._src.append(f'section {node.name}')
        self.compile(node.block)
    
    def compile_Label(self, node: Label):
        self._src.append(f'{node.name}:')
        self.compile(node.block)
    
    def compile_Global(self, node: Global):
        self._src.append(f'{self.indent_str}global {node.name}')
    
    def compile_DefineString(self, node: DefineString):
        self._src.append(f'{self.indent_str}{node.name} db \'{node.value}\', 0')
    
    def compile_StringLength(self, node: StringLength):
        self._src.append(f'{self.indent_str}{node.name} equ $ - {node.string}')
    
    def compile_Extern(self, node: Extern):
        self._src.append(f'{self.indent_str}extern {node.name}')
    
    def compile_Value(self, node: Value):
        return node.data
    
    def compile_RegisterName(self, node: RegisterName):
        return node.name
    
    def compile_Push(self, node: Push):
        self._src.append(f'{self.indent_str}push {self.compile(node.value)}')
    
    def compile_Call(self, node: Call):
        self._src.append(f'{self.indent_str}call {node.name}')
    
    def compile_Move(self, node: Move):
        self._src.append(f'{self.indent_str}mov {self.compile(node.dst)}, {self.compile(node.src)}')
    
    def compile_Add(self, node: Add):
        self._src.append(f'{self.indent_str}add {self.compile(node.lhs)}, {self.compile(node.rhs)}')
