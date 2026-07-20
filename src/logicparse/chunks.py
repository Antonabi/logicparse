from rich import print

class Chunk:
    def __init__(self, project) -> None:
        self._project = project
        self._reader = project._reader
        
        self._project._chunkDepth += 1

        # TSongObjectIdentifier CSongArchiver::StartObject(TSeqIDAndPointerGroup &)
        self.ident = self._reader.read(4).decode()[::-1]
        # in the original code it translates the chunk idents into a number (probably for an enum) but this isnt needed for this parser
        # 2: InSt; 4: TxSt; 7: Clip; 10: Trns; 11: AuFl; 12: Styl; 14: some table; 16: Hypr; 18: CSAs; 20: Envi; 25: MSeq; 30: GenM; 32: TxSq; 34: Grid; ... (idk if these are even remotely correct)
        self.chunkVersion = self._reader.readU16()

        # void TSeqIDAndPointerGroup::serialize(CSongArchiver &)
        self.pGroup = self._reader.readU32() # if this is bigger than 0x101 it increases a counter
        self.seqId = self._reader.readU32() # this also increases the counter but idk when
        self.subIndex = self._reader.readU32()
        self.subIndex2 = self._reader.readU32()

        # void CChunkMetaData::serialize(CSongArchiver &)
        self.mSize = self._reader.readU32()
        if self.mSize != 0:
            self.mVersion = self._reader.readU16()
        self.mChunkDataSize = self._reader.readU64()