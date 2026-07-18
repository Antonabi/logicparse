import _io
import os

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
        self.chunkLen = int.from_bytes(self._reader.read(8), byteorder="little")
        self._handleChunkData()

    def _handleChunkData(self):
        # here will be the chunk specific logic
        self.rawData = self._reader.read(self.chunkLen) # for now it just reads the entire chunk
class Project:
    def __init__(self, projPath: str) -> None:
        if os.path.basename(projPath) == "ProjectData":
            self.projPath = projPath
        elif os.path.basename(projPath).endswith(".logicx"):
            self.projPath = f"{projPath}/Alternatives/000/ProjectData" # idk if its always at /Alternatives/000 but I havent seen it in any other way
        else:
            raise Exception("tf you doing with the projPath bruv") # TODO: make an Exception class for this
        
    def __enter__(self):
        self._reader = open(self.projPath, "rb")

        self._header = self._reader.read(24)

        self.chunks = []
        while self._reader.tell() < os.fstat(self._reader.fileno()).st_size: # repeat till eof
            self.chunks.append(Chunk(self))
        return self

    def __exit__(self, exc_type, exc, tb):
        self._reader.close()