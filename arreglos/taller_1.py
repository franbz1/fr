from typing import Generic, TypeVar, List, Iterable

T = TypeVar('T')


class ArrayUtils(Generic[T]):
    """
    Wrapper around Python's list that exposes common array operations with type hints.
    """

    def __init__(self, initial: List[T]) -> None:
        """Initialize with a shallow copy of the provided list.

        The constructor requires a `list`. Passing `None` or any non-list will raise
        a TypeError to make the contract explicit.
        """
        if initial is None:
            raise TypeError("initial must be a list, not None")
        if not isinstance(initial, list):
            raise TypeError("initial must be a list")

        self._data: List[T] = initial

    # Access
    def get(self, index: int) -> T:
        """Return element at index (may raise IndexError)."""
        return self._data[index]

    def set(self, index: int, value: T) -> None:
        """Set element at index to value (may raise IndexError)."""
        self._data[index] = value

    # Insertion
    def append(self, value: T) -> None:
        """Append value to the end of the list."""
        self._data.append(value)

    def insert(self, index: int, value: T) -> None:
        """Insert value at index."""
        self._data.insert(index, value)

    def extend(self, values: Iterable[T]) -> None:
        """Extend list by appending elements from the iterable."""
        self._data.extend(values)

    # Deletion
    def pop(self, index: int = -1) -> T:
        """Remove and return item at index (default last)."""
        return self._data.pop(index)

    def remove(self, value: T) -> None:
        """Remove first occurrence of value (may raise ValueError)."""
        self._data.remove(value)

    def delete_at(self, index: int) -> None:
        """Delete item at index (may raise IndexError)."""
        del self._data[index]

    def clear(self) -> None:
        """Remove all items from the list."""
        self._data.clear()

    # Search
    def contains(self, value: T) -> bool:
        return value in self._data

    def index_of(self, value: T) -> int:
        """Return index of first occurrence of value (may raise ValueError)."""
        return self._data.index(value)

    def find_all(self, value: T) -> List[int]:
        """Return a list of indices where value occurs."""
        return [i for i, v in enumerate(self._data) if v == value]

    # 2D helpers
    def get_2d(self, row: int, col: int) -> T:
        """Return element at (row, col) for a 2D list (may raise IndexError).

        This helper expects that the underlying list contains sublists (rows).
        """
        row_list = self._data[row]
        return row_list[col]

    def delete_2d(self, row: int, col: int) -> None:
        """Delete the element at (row, col) for a 2D list (may raise IndexError).

        The element is removed from the row, shortening that row by one element.
        """
        row_list = self._data[row]
        del row_list[col]

    def index_in_row(self, row: int, value: T) -> int:
        """Return the index of the first occurrence of value in the specified row.

        Returns -1 if the value is not found. Raises IndexError if the row
        index is out of range, and TypeError if the row is not a sequence.
        """
        row_list = self._data[row]
        if not hasattr(row_list, '__iter__'):
            raise TypeError("row does not contain a sequence")
        for i, v in enumerate(row_list):
            if v == value:
                return i
        return -1


one_dimension = ArrayUtils([1, 2, 3, 4, 5]) # declaración de un array unidimensional con 5 elementos

two_dimension = ArrayUtils([[1, 1, 1], [2, 2, 2], [3, 3, 3]]) # declaración de un array bidimensional (matriz) con 3 filas y 3 columnas

print(one_dimension.get(1))  # acceder al segundo elemento (2) del arreglo unidimensional

two_dimension.delete_2d(2, 2) # eliminar el elemento de la tercera fila, tercera columna (índices 2,2)

print(two_dimension.get(1)[1])   # acceder al elemento de la segunda fila (índice 1) y segunda columna (índice 1) del arreglo bidimensional, lo que imprimirá 2

one_dimension.set(2, "estructura de datos")  # modificar el segundo elemento del arreglo unidimensional a "estructura de datos"

print(one_dimension.find_all("estructura de datos"))  # buscar todas las ocurrencias de "estructura de datos" en el arreglo unidimensional, lo que devolverá [2] ya que se encuentra en el índice 2

print(two_dimension.index_in_row(1, 2)) # buscar cualquier valor en la segunda fila y devolver su índice