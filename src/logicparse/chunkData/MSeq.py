from rich import print
from construct import Struct, Int8ul, Int16ul, Int32ul, Int64ul, If

from ..structs import *

"""
The struct for the chunk data of a `MSeq` chunk.
"""
MSeqChunkDataStruct = Struct(
    "songObjectHeader" / CSongObjectHeaderStruct,
    "name" / CLgStringStruct, # I named this field

    # void CMSeqData::Serialize(CSongArchiver &, int, TStatus, TEvsID)
    "theLeftCornerOffset" / Int64ul,
    "theFlagsAndColor" / Int16ul,
    "sTrackCnt" / Int16ul,
    "scoreCntL9" / Int16ul,
    "noteRangeLow" / Int8ul,
    "noteRange" / Int8ul,
    "sflags3" / Int8ul,
    Padding(1), # unused
    "numColumns" / Int16ul,
    Padding(32), # unused
    "groupFlags" / Int32ul,
    "theLength" / Int64ul,
    "signat" / Int32ul,
    "theSeqType" / Int16ul,
    "scoreflags" / Int8ul,
    "scoreglobal" / Int8ul,

    "SEQPARS" / SEQPARSStruct,

    "MEGAPARS" / MEGAPARSStruct,

    "theAlias" / Int32ul,
    "recordingNr" / Int32ul,

    "MORESEQPARS" / MORESEQPARSStruct,

    "textIndex" / Int32ul,
    "theGInstID" / Int32ul,
    "sortIndex" / Int16ul,
    "activeTakeOrCompBeforeRecording" / Int16ul,
    "theMutterTrack" / Struct( # its description is 'theMutterTrack.basicType' in logics binary, so im parsing it like that
        "basicType" / Int16ul # btw mutter means mother in german (so maybe its the master track) which would make sense since Emagic (the logic devs before apple bought it) were german and the english meaning doesnt seem to fit
    ),
    "theAliasCount" / Int16ul,
    "theMotherSeqID" / Int32ul,
    "theClockOffset" / Int64ul,
    "ssignclockoff" / Int64ul,
    "sactsign" / Int16ul,
    "chaseresults" / Struct( # same here
        "channel" / Int16ul,
        "status" / Int16ul,
        "lownums" / Int16ul,
        Padding(2), # this one is parsed like a normal field but has the name '_dummy_unused_1' so im not parsing it
        "midnums" / Int8ul,
        "othernums" / Int8ul,
        "sustain" / Int8ul,
        Padding(1) # same thing here but its called 'unused'
    ),
    "numTakesTracksBeforeRecording" / Int16ul,
    "theFlags2" / Int16ul, # why are there so many fields prefixed with "the"? is there a holy datatype im missing?
    Padding(2), # unused

    "QUAMOD" / QUAMODStruct,

    "qElasticPitch" / Struct(
        "parqua" / Int16ul
    ),
    # normally it would set mDummyVersionTest to 0 if chunkVersion > 2, but that doesnt work here
    "mDummyVersionTest" / If(this._.chunkVersion >= 2, Int32ul),
    "mRegionHarmoniesSeqIDForOwnMSeq" / If(this._.chunkVersion > 2, Int32ul),
    "sflags4" / If(this._.chunkVersion > 3, Int8ul)
)