from . import chunk

import _io
import os
from construct import Struct, Const, Int16ul, Int32ul, Int64ul, GreedyRange
from typing import Optional

fileStruct = Struct(
    "header" / Struct(
        # bool CSongArchiver::StartArchive(CArchiveMetaData &, int)
        "magic" / Const(b"#G\xc0\xab"), # in the original code its checking if "someRef?->mode? != 1 || magicBuffer == L'\xabc04723'" but its always called with mode=1, so that should never run but it does, so idk whats with that and I also dont know why its checking against that weird flipped magic
        "songVersion" / Int16ul,
        "mFileVersion" / Int16ul,

        "metaData" / Struct( # my name
            # void CArchiveMetaData::serialize(CSongArchiver &)
            "mSize" / Int32ul,
            "mVersion" / Int16ul,
            "mPointerSize" / Int16ul,
        ),

        # bool CSongArchiver::StartArchive(CArchiveMetaData &, int)
        "mCompleteSize" / Int64ul
    ),
    "songChunk" / chunk.ChunkStruct, # the song chunk is parsed in a seperate call in the original code,
    "chunks" / GreedyRange(chunk.ChunkStruct)
)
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

        self.file = fileStruct.parse_file(self.projPath)

    def write(self, projPath: Optional[str]):
        projPath = self.projPath if projPath == None else projPath
        with open(projPath, "wb") as f:
            f.write(fileStruct.build(self.file))