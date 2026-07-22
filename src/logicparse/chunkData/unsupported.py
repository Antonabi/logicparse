from rich import print

class UnsupportedChunkData:
    """
    The chunk data of a chunk that doesnt have parsing logic yet. This will just read the raw bytes of the chunk.
    """
    def __init__(self, chunk) -> None:
        self._project = chunk._project
        self._reader = self._project._reader
        self._chunk = chunk

        self.rawData = self._reader.read(self._chunk.mChunkDataSize)