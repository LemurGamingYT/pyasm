from target.x86_64 import X86_64Target
from ir import (
    Program, Block, Section, Label, Global, Extern, DefineString, StringLength, Value, RegisterName,
    Push, Call, Move, Add
)


def main():
    program = Program([
        Section('.data', Block([
            DefineString('message', 'Hello, world!'),
            StringLength('message_length', 'message')
        ])),
        Section('.text', Block([
            Global('_WinMain@16'),
            Extern('_GetStdHandle@4'),
            Extern('_WriteConsoleA@20'),
            Extern('_ExitProcess@4')
        ])),
        Label('_WinMain@16', Block([
            Push(Value(-11)),
            Call('_GetStdHandle@4'),
            Move(RegisterName('ecx'), RegisterName('eax')),

            Push(Value(0)),
            Push(Value('message_length')),
            Push(Value('message')),
            Push(RegisterName('ecx')),
            Call('_WriteConsoleA@20'),
            Add(RegisterName('esp'), Value(16)),

            Push(Value(0)),
            Call('_ExitProcess@4')
        ]))
    ])
    
    target = X86_64Target()
    target.compile_to_exe(program)


if __name__ == '__main__':
    main()
