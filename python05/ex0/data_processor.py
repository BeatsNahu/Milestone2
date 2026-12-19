import typing
from abc import ABC, abstractmethod

class DataProcessor(ABC):

    @abstractmethod
    def validate(self, data: any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: any) -> None:
        pass

    '''
    Deberia funcionar como un yield? Para "consumir" el ultimo valor y retornarlo?
    '''
    def output(self) -> tuple[int, str]:


class NumericProcessor(DataProcessor):
    '''
    Quiero:
    1. Crear una lista de valores permitidos
    2. Validar el valor
    '''
    def validate(self, data: any) -> bool:
        types: list[any] = [int, float, list[int], list[float], list[int, float], list[float, int]]
        if type(data) is in types_allowed:
            return True
        return False
    '''
    Quiero:
    1. Validar el valor usando la funcion
    2. Si asi es, cambiar el valor a str, si es lista iterar
    3. Guardar el valor, en algo como LIFO (last in first out) para la funcion output
    '''
    def ingest(self, data: any) -> None:
        if self.validate(data) == True:


class TextProcessor(DataProcessor):
    def validate(self, data: any) -> bool:
        

    def ingest(self, data: any) -> None:
       

class LogProcessor(DataProcessor):
    def validate(self, data: any) -> bool:
        

    def ingest(self, data: any) -> None:



def main() -> None:
    print("=== Code Nexus - Data Processor ===")
    print()


if __name__ == "__main__":
    main()
