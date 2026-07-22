from . import chunk

import _io
import os

class Reader: # TODO: make this inherit _io.BufferedReader or some shit
    """
    Basically just `_io.BufferedReader` with extra functionality.
    """
    def __init__(self, rawReader: _io.BufferedReader) -> None:
        self._rawReader = rawReader
    
    # fixed sizes
    def readU8(self) -> int:
        """Reads an unsigned 8-Bit integer.

        Returns:
            int: The read integer.
        """
        return int.from_bytes(self._rawReader.read(1), byteorder="little")
    
    def readU16(self) -> int:
        """Reads an unsigned 16-Bit integer.
        
        Returns:
            int: The read integer.
        """
        return int.from_bytes(self._rawReader.read(2), byteorder="little")
    
    def readU32(self) -> int:
        """Reads an unsigned 32-Bit integer.
                
        Returns:
            int: The read integer.
        """
        return int.from_bytes(self._rawReader.read(4), byteorder="little")
    
    def readU64(self) -> int:
        """Reads an unsigned 64-Bit integer.
                        
        Returns:
            int: The read integer.
        """
        return int.from_bytes(self._rawReader.read(8), byteorder="little")
    

    def read(self, size: int) -> bytes:
        """Reads an arbitrary amount of data. Basically just `_io.BufferedReader.read`.

        Args:
            size (int): Size in bytes.

        Returns:
            bytes: The read bytes.
        """
        return self._rawReader.read(size)
    

    def tell(self) -> int:
        return self._rawReader.tell()
    
    def close(self) -> None:
        self._rawReader.close()

    def fileno(self) -> int:
        return self._rawReader.fileno()


class Header:
    """
    The file header.
    """
    def __init__(self, project: Project) -> None:
        self._project = project
        self._reader = project._reader

        self._project._chunkDepth = 0

        # bool CSongArchiver::StartArchive(CArchiveMetaData &, int)
        self.magic = self._reader.read(4)
        if self.magic != b"#G\xc0\xab": # in the original code its checking if "someRef?->mode? != 1 || magicBuffer == L'\xabc04723'" but its always called with mode=1, so that should never run but it does, so idk whats whith that and I also dont know why its checking against that weird flipped magic
            raise Exception("Invalid magic.")
        self.songVersion = self._reader.readU16()
        self.mFileVersion = self._reader.readU16()
        
        # void CArchiveMetaData::serialize(CSongArchiver &)
        self.mSize = self._reader.readU32()
        self.mVersion = self._reader.readU16()
        self.mPointerSize = self._reader.readU16()
        
        # bool CSongArchiver::StartArchive(CArchiveMetaData &, int)
        self.mCompleteSize = self._reader.readU64()
class Project:
    """
    The logic project.
    """
    def __init__(self, projPath: str) -> None:
        if os.path.basename(projPath) == "ProjectData":
            self.projPath = projPath
        elif os.path.basename(projPath).endswith(".logicx"):
            self.projPath = f"{projPath}/Alternatives/000/ProjectData" # idk if its always at /Alternatives/000 but I havent seen it in any other way
        else:
            raise Exception("tf you doing with the projPath bruv") # TODO: make an Exception class for this
        
    def __enter__(self):
        self._reader = Reader(open(self.projPath, "rb"))
        
        self._chunkDepth = 0
        self._mode = 1 # is 1 when its read, 0 when written and 2 when something else is that idk of

        self.header = Header(self)
        self.songChunk = chunk.Chunk(self) # the song chunk is parsed in a seperate call in the original code
        
        self.chunks: list[chunk.Chunk] = []
        
        while self._reader.tell() < os.fstat(self._reader.fileno()).st_size: # repeat till eof
            self.chunks.append(chunk.Chunk(self))

        return self

    def __exit__(self, exc_type, exc, tb):
        self._reader.close()