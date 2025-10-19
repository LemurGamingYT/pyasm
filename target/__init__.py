from abc import ABC, abstractmethod

from ir import Node


class Target(ABC):
    @abstractmethod
    def compile_to_str(self, node: Node):
        ...
    
    @abstractmethod
    def compile_to_exe(self, node: Node):
        ...

    def compile(self, node: Node):
        method_name = f'compile_{node.__class__.__name__}'
        method = getattr(self, method_name, None)
        if method is None:
            raise NotImplementedError(f'No method for {node.__class__.__name__}')
        
        return method(node)
