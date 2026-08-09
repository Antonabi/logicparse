from ..structs import *

from construct import Struct, Int8ul, Int16ul, Int32ul, Int64ul, Bytes, RepeatUntil

"""
The struct for the chunk data of a `Song` chunk.
"""
SongChunkDataStruct = Struct(
    "FVARS" / FVARSStruct[2], # for some reason its called twice?? (they are slightly different btw)

    # void CSong::serializeHeader(CSongArchiver &, int, bool, TSongObjAttrMap *)
    "print" / Bytes(120), # always zeroes in my experience
    "printvalid" / Int8ul,
    "IntelConverted" / Int8ul,
    "old_windows" / Int8ul,
    "winhidden" / Int8ul,
    Padding(170), # unused
    "clockOutDrivers" / Bytes(16), # maybe its an array (its parsed with one call though)
    "appleLoopRenderQuality" / Int8ul,
    "freeRecordingResolution" / Int8ul,
    "numActiveMidiClockOutputs" / Int8ul,
    "freeRecording_followTempo_dragged" / Int8ul,
    "selBasedFlags" / Int8ul,
    "selBasedGainOption" / Int8ul,
    "freeRecordingFlags" / Int8ul,
    "_rightACSNote" / Int8ul,
    "lastSavedWithApp" / Int8ul,
    "premiumFlags" / Int8ul,
    "editedStateLocked" / Int8ul, # here it checks if mode is 2 and after setting a few variables it reads it again into another one?
    # after reading it checks if mode is 1 (read) and zeroes it out
    "libraryFocus" / Int8ul,
    "rightACS" / Int8ul,
    "tempFlags" / Int8ul,
    Padding(182), # unused
    "lastSavedWithSongVersion" / Int16ul,
    "fNeedsCompile" / Int16ul, # here it basically does the same thing as with editedStateLocked
    "fCompileBlocked" / Int16ul, # same here, but it zeroes some other value
    "savedCompileState" / Int16ul, # here it resets itself again
    "generalSettings" / Int16ul,
    "sendMidiClock" / Int16ul,
    "midiClockAutoCompensate" / Int16ul,
    "sendMidiTimeCode" / Int16ul,
    "sendMidiMachineControl" / Int16ul,
    "defaultMarkerColor" / Int32ul,
    "defaultColorPatternTrack" / Int32ul,
    Padding(428), # unused
    "clockDelayMicroseconds" / Int32ul[16],
    "defaultClipIDGenerativeInst" / Int32ul, # the same thing happens like with globalHarmonyFolderID
    "defaultClipIDAudio" / Int32ul, # same here
    "defaultClipIDMidi" / Int32ul, # same here
    "defaultGridID" / Int32ul, # same here
    "lastSendOnFaderInst" / Int32ul,
    "defaultColorDrummerTrack" / Int32ul,
    "defaultColorInstTrack" / Int32ul,
    "defaultColorAudioTrack" / Int32ul,
    "tronFlags" / Int32ul,
    "mMemChangeEventsOnly" / Int32ul, # happens the same as at editedStateLocked
    "editorFlags" / Int32ul,
    "userEditedFlags" / Int32ul,
    "freeRecordingExportModeAddFile" / Int32ul,
    # from now on I wont look that closes at whats happening, since I just want to parse the chunk first
    "freeRecordingExportMode" / Int32ul,
    Padding(4), # unused
    "trackAlternativesFolderID" / Int32ul,
    "_firstGAUDIOOUT" / Int32ul,
    "_rightACSGindex" / Int32ul,
    "createdWithApp" / Int8ul,
    "createdWithSongVersion" / Int16ul,
    "freeTempoRecordingOptions" / Int8ul,
    "projectNotesID" / Int32ul,
    "missingUserAudioFilesCount" / Int32ul,
    "mMemChangeCount" / Int32ul,
    "songEncoding" / Int32ul,
    Padding(4), # unused
    "mChangeLengthFactor" / Int32ul,
    Padding(80), # unused (these are actually ten calls of eight bytes but thats nicer)
    "mReadFromVersion" / Int32ul,

    "MORESEQPARS" / MORESEQPARSStruct,

    Padding(886), # its called zeroedSpace.data() and its length is dynamically calculated, so idk if its always that (I've tested it on a few of my projects and its always the same, but idk how credible that is)

    "songEndBeforeRecordStart" / Int64ul,
    "currentUserInteractionID" / Int16ul,
    "mUUID" / CUUIDBaseStruct, # its inited as a "CUUIDBase" which is defined in MACore, where its handled like a CFUUID so I think its the same? (and im pretty sure I can just parse those with the parse uuid lib)
    "currentTakeOrCompID" / Int32ul,
    
    # void CNoteRepeatPars::serialize(CSongArchiver &, int)
    "noteRepeatVersion" / Int8ul,
    "enabledFlags" / Int8ul,
    "modSourceEnabledFlags" / Int8ul,
    "rate" / Int8ul,
    "rateModSource" / Int8ul,
    "rateModSourceMin" / Int8ul,
    "rateModSourceMax" / Int8ul,
    "noteValueExtension" / Int8ul,
    "velocity" / Int8ul,
    "velAdd" / Int8ul,
    "velocityModSource" / Int8ul,
    "velocityModSourceMin" / Int8ul,
    "velocityModSourceMax" / Int8ul,
    "velocityModSourceMinRel" / Int8ul,
    "velocityModSourceMaxRel" / Int8ul,
    "gate" / Int8ul,
    "gateModSource" / Int8ul,
    "gateModSourceMin" / Int8ul,
    "gateModSourceMax" / Int8ul,
    "remoteKeysLow" / Int8ul,
    "remoteKeysHigh" / Int8ul,
    "keyRemoteGateLow" / Int8ul,
    "keyRemoteGateMid" / Int8ul,
    "keyRemoteGateHigh" / Int8ul,
    "reserve" / Bytes(8), # bytesWithLen

    # here it checks something and does something complicated that never gets called in my experience, so the following line is what happens in the else
    "MORESEQPARS_2" / MORESEQPARSStruct, # thats my name, it doesnt have one ofc

    "readObjectUuids" / RepeatUntil(lambda obj,lst,ctx: 34 < obj.g, ReadObjectUuidStruct), # parse until g is larger than 34
    "readObjectModDates" / RepeatUntil(lambda obj,lst,ctx: 34 < obj.g, ReadObjectModDateStruct) # same here
)