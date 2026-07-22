from ..classes import *

class SongChunkData:
    """
    The chunk data of a `Song` chunk.
    """
    def __init__(self, chunk) -> None:
        self._project = chunk._project
        self._reader = self._project._reader
        self._chunk = chunk

        self.FVARS = [ # for some reason its called twice?? (they are slightly different btw)
            FVARS(self),
            FVARS(self)
        ]
        # # void CSong::serializeHeader(CSongArchiver &, int, bool, TSongObjAttrMap *)
        self.print = self._reader.read(120) # always zeroes in my experience
        self.printvalid = self._reader.readU8()
        self.IntelConverted = self._reader.readU8()
        self.old_windows = self._reader.readU8()
        self.winhidden = self._reader.readU8()
        self._reader.read(170) # unused
        self.clockOutDrivers = self._reader.read(16)
        self.appleLoopRenderQuality = self._reader.readU8()
        self.freeRecordingResolution = self._reader.readU8()
        self.numActiveMidiClockOutputs = self._reader.readU8()
        self.freeRecording_followTempo_dragged = self._reader.readU8()
        self.selBasedFlags = self._reader.readU8()
        self.selBasedGainOption = self._reader.readU8()
        self.freeRecordingFlags = self._reader.readU8()
        self._rightACSNote = self._reader.readU8()
        self.lastSavedWithApp = self._reader.readU8()
        self.premiumFlags = self._reader.readU8()
        self.editedStateLocked = self._reader.readU8() # here it checks if mode is 2 and after setting a few variables it reads it again into another one?
        # after reading it checks if mode is 1 (read) and zeroes it out
        self.libraryFocus = self._reader.readU8()
        self.rightACS = self._reader.readU8()
        self.tempFlags = self._reader.readU8()
        self._reader.read(182) # unused
        self.lastSavedWithSongVersion = self._reader.readU16()
        self.fNeedsCompile = self._reader.readU16() # here it basically does the same thing as with editedStateLocked
        self.fCompileBlocked = self._reader.readU16() # same here, but it zeroes some other value
        self.savedCompileState = self._reader.readU16() # here it resets itself again
        self.generalSettings = self._reader.readU16()
        self.sendMidiClock = self._reader.readU16()
        self.midiClockAutoCompensate = self._reader.readU16()
        self.sendMidiTimeCode = self._reader.readU16()
        self.sendMidiMachineControl = self._reader.readU16()
        self.defaultMarkerColor = self._reader.readU32()
        self.defaultColorPatternTrack = self._reader.readU32()
        self._reader.read(428) # unused
        self.clockDelayMicroseconds = [self._reader.readU32() for delay in range(16)]
        self.defaultClipIDGenerativeInst = self._reader.readU32() # the same thing happens like with globalHarmonyFolderID
        self.defaultClipIDAudio = self._reader.readU32() # same here
        self.defaultClipIDMidi = self._reader.readU32() # same here
        self.defaultGridID = self._reader.readU32() # same here
        self.lastSendOnFaderInst = self._reader.readU32()
        self.defaultColorDrummerTrack = self._reader.readU32()
        self.defaultColorInstTrack = self._reader.readU32()
        self.defaultColorAudioTrack = self._reader.readU32()
        self.tronFlags = self._reader.readU32()
        self.mMemChangeEventsOnly = self._reader.readU32() # happens the same as at editedStateLocked
        self.editorFlags = self._reader.readU32()
        self.userEditedFlags = self._reader.readU32()
        self.freeRecordingExportModeAddFile = self._reader.readU32()
        # from now on I wont look that closes at whats happening, since I just want to parse the chunk first
        self.freeRecordingExportMode = self._reader.readU32()
        self._reader.read(4) # unused
        self.trackAlternativesFolderID = self._reader.readU32()
        self._firstGAUDIOOUT = self._reader.readU32()
        self._rightACSGindex = self._reader.readU32()
        self.createdWithApp = self._reader.readU8()
        self.createdWithSongVersion = self._reader.readU16()
        self.freeTempoRecordingOptions = self._reader.readU8()
        self.projectNotesID = self._reader.readU32()
        self.missingUserAudioFilesCount = self._reader.readU32()
        self.mMemChangeCount = self._reader.readU32()
        self.songEncoding = self._reader.readU32()
        self._reader.read(4) # unused
        self.mChangeLengthFactor = self._reader.readU32()
        self._reader.read(80) # unused (these are actually ten calls of eight bytes but thats nicer)
        self.mReadFromVersion = self._reader.readU32()

        self.MORESEQPARS = MORESEQPARS(self)

        self._reader.read(886) # its called zeroedSpace.data() and its length is dynamically calculated, so idk if its always that (I've tested it on a few of my projects and its always the same, but idk how credible that is)
        self.songEndBeforeRecordStart = self._reader.readU64()
        self.currentUserInteractionID = self._reader.readU16()
        self.mUUID = uuid.UUID(bytes=self._reader.read(16)) # its inited as a "CUUIDBase" which is defined in MACore, where its handled like a CFUUID so I think its the same? (and im pretty sure I can just parse those with the parse uuid lib)
        self.currentTakeOrCompID = self._reader.readU32()
        
        # void CNoteRepeatPars::serialize(CSongArchiver &, int)
        self.noteRepeatVersion = self._reader.readU8()
        self.enabledFlags = self._reader.readU8()
        self.modSourceEnabledFlags = self._reader.readU8()
        self.rate = self._reader.readU8()
        self.rateModSource = self._reader.readU8()
        self.rateModSourceMin = self._reader.readU8()
        self.rateModSourceMax = self._reader.readU8()
        self.noteValueExtension = self._reader.readU8()
        self.velocity = self._reader.readU8()
        self.velAdd = self._reader.readU8()
        self.velocityModSource = self._reader.readU8()
        self.velocityModSourceMin = self._reader.readU8()
        self.velocityModSourceMax = self._reader.readU8()
        self.velocityModSourceMinRel = self._reader.readU8()
        self.velocityModSourceMaxRel = self._reader.readU8()
        self.gate = self._reader.readU8()
        self.gateModSource = self._reader.readU8()
        self.gateModSourceMin = self._reader.readU8()
        self.gateModSourceMax = self._reader.readU8()
        self.remoteKeysLow = self._reader.readU8()
        self.remoteKeysHigh = self._reader.readU8()
        self.keyRemoteGateLow = self._reader.readU8()
        self.keyRemoteGateMid = self._reader.readU8()
        self.keyRemoteGateHigh = self._reader.readU8()
        self.reserve = self._reader.read(8) # bytesWithLen
        # here it checks something and does something complicated that never gets called in my experience, so the following line is what happens in the else
        self.MORESEQPARS_2 = MORESEQPARS(self) # that my name, it doesnt have one ofc

        self.readObjectUuids: list[ReadObjectUuid] = []
        while True:
            objectUuid = ReadObjectUuid(self)
            self.readObjectUuids.append(objectUuid)
            if 34 < objectUuid.g:
                break

        self.readObjectModDates: list[ReadObjectModDate] = []
        while True:
            objectModDate = ReadObjectModDate(self)
            self.readObjectModDates.append(objectModDate)
            if 34 < objectModDate.g:
                break