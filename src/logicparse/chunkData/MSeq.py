from rich import print

from ..classes import *

class MSeqChunkData:
    """
    The chunk data of a `MSeq` chunk.
    """
    def __init__(self, chunk) -> None:
        self._project = chunk._project
        self._reader = self._project._reader
        self._chunk = chunk

        self.songObjectHeader = CSongObjectHeader(self)
        self.maybeName = CLgString(self) # my name

        # void CMSeqData::Serialize(CSongArchiver &, int, TStatus, TEvsID)
        self.theLeftCornerOffset = self._reader.readU64()
        self.theFlagsAndColor = self._reader.readU16()
        self.sTrackCnt = self._reader.readU16()
        self.scoreCntL9 = self._reader.readU16()
        self.noteRangeLow = self._reader.readU8()
        self.noteRange = self._reader.readU8()
        self.sflags3 = self._reader.readU8()
        self._reader.read(1) # unused
        self.numColumns = self._reader.readU16()
        self._reader.read(32) # unused
        self.groupFlags = self._reader.readU32()
        self.theLength = self._reader.readU64()
        self.signat = self._reader.readU32()
        self.theSeqType = self._reader.readU16()
        self.scoreflags = self._reader.readU8()
        self.scoreglobal = self._reader.readU8()

        self.SEQPARS = SEQPARS(self)

        # void MEGAPARS::serialize(CSongArchiver &, int)
        self.smegamb3 = self._reader.readU8()
        self.smegasub = self._reader.readU8()
        self.smegacha = self._reader.readU8()
        self.smega = self._reader.readU8()

        # void CMSeqData::Serialize(CSongArchiver &, int, TStatus, TEvsID)
        self.theAlias = self._reader.readU32()
        self.recordingNr = self._reader.readU32()

        self.MORESEQPARS = MORESEQPARS(self)

        self.textIndex = self._reader.readU32()
        self.theGInstID = self._reader.readU32()
        self.sortIndex = self._reader.readU16()
        self.activeTakeOrCompBeforeRecording = self._reader.readU16()
        self.theMutterTrack = { # its description is 'theMutterTrack.basicType' in logics binary, so im parsing it like that, maybe I should make it a class too
            "basicType": self._reader.readU16()
        }
        self.theAliasCount = self._reader.readU16()
        self.theMotherSeqID = self._reader.readU32()
        self.theClockOffset = self._reader.readU64()
        self.ssignclockoff = self._reader.readU64()
        self.sactsign = self._reader.readU16()
        self.chaseresults = { # same here
            "channel": self._reader.readU16(),
            "status": self._reader.readU16(),
            "lownums": self._reader.readU16(),
            "_dummy_unused_1": self._reader.readU16(), # TODO: make it just skip this
            "midnums": self._reader.readU8(),
            "othernums": self._reader.readU8(),
            "sustain": self._reader.readU8(),
            "unused": self._reader.readU8() # maybe this one too
        }
        self.numTakesTracksBeforeRecording = self._reader.readU16()
        self.theFlags2 = self._reader.readU16() # why are there so many fields prefixed with "the"? is there a holy datatype im missing?
        self._reader.read(2) # unused

        self.QUAMOD = QUAMOD(self)

        self.qElasticPitch = {
            "parqua": self._reader.readU16()
        }
        if self._chunk.chunkVersion < 2: # sorry for the weird logic here, I copied this straight from ghidra to make sure it works
            self.mDummyVersionTest = 0
        else:
            self.mDummyVersionTest = self._reader.readU32()
            if 2 < self._chunk.chunkVersion:
                self.mRegionHarmoniesSeqIDForOwnMSeq = self._reader.readU32()
                if 3 < self._chunk.chunkVersion:
                    self.sflags4 = self._reader.readU8()