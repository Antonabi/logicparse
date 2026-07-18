import _io
import os

class Reader: # TODO: make this inherit _io.BufferedReader or some shit
    def __init__(self, rawReader: _io.BufferedReader) -> None:
        self._rawReader = rawReader
    
    # fixed sizes
    def readU8(self) -> int:
        return int.from_bytes(self._rawReader.read(1), byteorder="little")
    
    def readU16(self) -> int:
        return int.from_bytes(self._rawReader.read(2), byteorder="little")
    
    def readU32(self) -> int:
        return int.from_bytes(self._rawReader.read(4), byteorder="little")
    
    def readU64(self) -> int:
        return int.from_bytes(self._rawReader.read(8), byteorder="little")
    

    def read(self, size: int):
        return self._rawReader.read(size)
    

    def tell(self) -> int:
        return self._rawReader.tell()
    
    def close(self) -> None:
        self._rawReader.close()

    def fileno(self) -> int:
        return self._rawReader.fileno()


class CSongArchiver:
    def __init__(self, parent: Project) -> None:
        self.parent = parent
        self._reader = parent._reader

    def startArchive(self):
        self.magic = self._reader.read(4)

class Project:
    def __init__(self, projPath: str) -> None:
        if os.path.basename(projPath) == "ProjectData":
            self.projPath = projPath
        elif os.path.basename(projPath).endswith(".logicx"):
            self.projPath = f"{projPath}/Alternatives/000/ProjectData" # idk if its always at /Alternatives/000 but I havent seen it in any other way
        else:
            raise Exception("tf you doing with the projPath bruv") # TODO: make an Exception class for this
        
    def __enter__(self):
        self._reader = Reader(open(self.projPath, "rb"))
        songArchive = CSongArchiver(self)
        songArchive.startArchive()

        return self

    def __exit__(self, exc_type, exc, tb):
        self._reader.close()