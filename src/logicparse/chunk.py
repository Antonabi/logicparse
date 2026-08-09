from rich import print
from construct import Struct, Int16ul, Int32ul, Int64ul, Bytes, If, Switch, this, Adapter

from .chunkData import *

class IdentAdapter(Adapter):
    def _decode(self, obj: bytes, context, path):
        return obj.decode()[::-1]

    def _encode(self, obj, context, path):
        if len(obj) != 4:
            raise OverflowError(f"Ident '{obj}' not right size (4).")
        obj = obj[::-1].encode()

        return obj

IdentStruct = IdentAdapter(Bytes(4))

ChunkStruct = Struct(
    "ident" / IdentStruct,
    # in the original code it translates the chunk idents into a number (probably for an enum) but this isnt needed for this parser
    # 2: InSt; 4: TxSt; 7: Clip; 10: Trns; 11: AuFl; 12: Styl; 14: some table; 16: Hypr; 18: CSAs; 20: Envi; 25: MSeq; 30: GenM; 32: TxSq; 34: Grid; ... (idk if these are even remotely correct)
    "chunkVersion" / Int16ul,

    # void TSeqIDAndPointerGroup::serialize(CSongArchiver &)
    "pGroup" / Int32ul, # if this is bigger than 0x101 it increases a counter
    "seqID" / Int32ul, # this also increases the counter but idk when
    "subIndex" / Int32ul,
    "subIndex2" / Int32ul,

    # void CChunkMetaData::serialize(CSongArchiver &)
    "mSize" / Int32ul,

    "mVersion" / If(this.mSize != 0, Int16ul),
    "mChunkDataSize" / Int64ul,

    "data" / Switch(this.ident, {
        "Song": SongChunkDataStruct,
        "MSeq": MSeqChunkDataStruct
    }, default=UnsupportedChunkDataStruct)
)