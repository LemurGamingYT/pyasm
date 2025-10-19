from dataclasses import dataclass, field
from typing import Any, Union


@dataclass
class Node:
    pass

@dataclass
class Program(Node):
    nodes: list[Node] = field(default_factory=list)

@dataclass
class Block(Node):
    nodes: list[Node] = field(default_factory=list)

@dataclass
class Section(Node):
    name: str
    block: Block

@dataclass
class Label(Node):
    name: str
    block: Block

@dataclass
class Global(Node):
    name: str

@dataclass
class Extern(Node):
    name: str

@dataclass
class DefineString(Node):
    name: str
    value: str

@dataclass
class StringLength(Node):
    name: str
    string: str

@dataclass
class Value(Node):
    data: Any

@dataclass
class RegisterName(Node):
    name: str

@dataclass
class Push(Node):
    value: Union[Value, RegisterName]

@dataclass
class Call(Node):
    name: str

@dataclass
class Move(Node):
    src: Union[Value, RegisterName]
    dst: RegisterName

@dataclass
class Add(Node):
    lhs: Union[Value, RegisterName]
    rhs: Union[Value, RegisterName]
