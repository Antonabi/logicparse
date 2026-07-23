from rich import print
import uuid

from .chunkData import *


CHUNK_IDENT_MAP = {
    "Song": SongChunkData,
    "MSeq": MSeqChunkData
}

class Chunk:
    def __init__(self, project) -> None:
        self._project = project
        self._reader = project._reader
        
        self._project._chunkDepth += 1

        # TSongObjectIdentifier CSongArchiver::StartObject(TSeqIDAndPointerGroup &)
        self.ident: str = self._reader.read(4).decode()[::-1]
        # in the original code it translates the chunk idents into a number (probably for an enum) but this isnt needed for this parser
        # 2: InSt; 4: TxSt; 7: Clip; 10: Trns; 11: AuFl; 12: Styl; 14: some table; 16: Hypr; 18: CSAs; 20: Envi; 25: MSeq; 30: GenM; 32: TxSq; 34: Grid; ... (idk if these are even remotely correct)
        self.chunkVersion: int = self._reader.readU16()

        # void TSeqIDAndPointerGroup::serialize(CSongArchiver &)
        self.pGroup: int = self._reader.readU32() # if this is bigger than 0x101 it increases a counter
        self.seqID: int = self._reader.readU32() # this also increases the counter but idk when
        self.subIndex: int = self._reader.readU32()
        self.subIndex2: int = self._reader.readU32()

        # void CChunkMetaData::serialize(CSongArchiver &)
        self.mSize: int = self._reader.readU32()
        if self.mSize != 0:
            self.mVersion: int = self._reader.readU16()
        self.mChunkDataSize: int = self._reader.readU64()

        chunkStart = self._reader.tell()

        if CHUNK_IDENT_MAP.get(self.ident):
            self.data = CHUNK_IDENT_MAP[self.ident](self)
        else:
            self.data = UnsupportedChunkData(self)

        if self._reader.tell() != chunkStart + self.mChunkDataSize:
            raise Exception(f"{self.ident} chunk didnt read data correctly. offset: {self._reader.tell()-(chunkStart + self.mChunkDataSize)}")