from rich import print
from construct import Struct, Bytes, this

"""
The chunk data of a chunk that doesnt have parsing logic yet. This will just read the raw bytes of the chunk.
"""
UnsupportedChunkDataStruct = Struct(
    "rawData" / Bytes(this._.mChunkDataSize)
)