import _io
from rich import print

class Chunk:
    def __init__(self, parent: Project) -> None:
        self._reader = parent._reader

        self.type = self._reader.read(4).decode()[::-1] # flip the type
        self._reader.read(2) # some u16
        self._reader.read(4) # some u32
        self.chunkId = int.from_bytes(self._reader.read(4)) # idk if this is something
        self._reader.read(4) # some u32
        self._reader.read(4) # some u32
        self._reader.read(6) # six bytes that are always the same
        chunkLen = int.from_bytes(self._reader.read(8), byteorder="little")

    def _handleChunks(self):
        # here will be the chunk specific logic
        pass
class Project:
    def __init__(self, projReader: _io.BufferedReader) -> None:
        self._reader = projReader

        self._header = self._reader.read(24)

        print(self._header)
        self.chunks = []
        Chunk(self)