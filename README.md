# Logicparse

A parser for Logic Pro X's files.

For now it can only parse the `Song` and the `MSeq` chunks and I dont even know how reliable, but it does it.
I made this because I started to look at logics parsing logic with ghidra and actually found that basically everything was named (although it wasnt that easy), so I made a little frida script which hooks the functions that are called called while parsing that automatically creates parsing code for me. (while also looking at the decompiled code)  

Also big thanks to fastfourier666s [cigol](https://gitlab.com/fastfourier666/cigol) for being very helpful at the start (even though everything in this repo is by me).  

Also dont expect it to work at all, this thing is very buggy but feel free to me tell what broke so I can make the parser better (:  
(And this library has a very weird structure, Im planning to change that in the future but this works for now)

## Installation

This thing is not at all ready to be put on pypi (idk if it ever will be) so you have to clone it and install it locally:

```bash
git clone https://github.com/Antonabi/logicparse.git
pip install -e logicparse
```

## Usage

The whole library right now is based on the concept of classes passing around a file reader (its reading the file directly from disc, not from ram), so you have to open a project like you would open a file:

```python
import logicparse

with logicparse.Project("myproject.logicx") as project: # you can also put in the ProjectData file directly like "myproject.logicx/Alternatives/000/ProjectData"
    print(project.header.__dict__) # I havent added a __repr__ to every class yet
    print(project.songChunk.__dict__) # its parsed as a seperate call in logics code too, so I've made it an attribute, not just a chunk in the project.chunks list
    print(project.songChunk.data.__dict__)
```

output:

```python
{ # header
    '_project': <logicparse.Project object at 0x102dfa510>,
    '_reader': <logicparse.Reader object at 0x102dfa660>,
    'magic': b'#G\xc0\xab',
    'songVersion': 2512,
    'mFileVersion': 3,
    'mSize': 4,
    'mVersion': 1,
    'mPointerSize': 8,
    'mCompleteSize': 253243
}
{ # chunk header
    '_project': <logicparse.Project object at 0x102dfa510>,
    '_reader': <logicparse.Reader object at 0x102dfa660>,
    'ident': 'Song',
    'chunkVersion': 6,
    'pGroup': 4294967295,
    'seqID': 4294967295,
    'subIndex': 4294967295,
    'subIndex2': 4294967295,
    'mSize': 2,
    'mVersion': 2,
    'mChunkDataSize': 21396,
    'data': <logicparse.chunks.SongChunkData object at 0x102dfaa50>
}
{ # ive shortened here so you can read it
    '_project': <logicparse.Project object at 0x102dfa510>,
    '_reader': <logicparse.Reader object at 0x102dfa660>,
    '_chunk': <logicparse.chunks.Chunk object at 0x102dfa900>,
    'FVARS': [<logicparse.chunks.FVARS object at 0x102dfaba0>, <logicparse.chunks.FVARS object at 0x102dfae40>],
    'print': b'\x00...',
    'printvalid': 0,
    'IntelConverted': 0,
    'old_windows': 0,
    'winhidden': 0,
    'clockOutDrivers': b'\x00...',
    'appleLoopRenderQuality': 1,
    'freeRecordingResolution': 0,
    'numActiveMidiClockOutputs': 1,
    'freeRecording_followTempo_dragged': 0,
    'selBasedFlags': 0,
    'selBasedGainOption': 0,
    'freeRecordingFlags': 0,
    '_rightACSNote': 0,
    'lastSavedWithApp': 0,
    'premiumFlags': 0,
    'editedStateLocked': 0,
    'libraryFocus': 0,
    'rightACS': 0,
    'tempFlags': 0,
    'lastSavedWithSongVersion': 2512,
    'fNeedsCompile': 0,
    'fCompileBlocked': 0,
    'savedCompileState': 0,
    'generalSettings': 16,
    'sendMidiClock': 0,
    'midiClockAutoCompensate': 0,
    'sendMidiTimeCode': 0,
    'sendMidiMachineControl': 0,
    'defaultMarkerColor': 0,
    'defaultColorPatternTrack': 19,
    'clockDelayMicroseconds': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    'defaultClipIDGenerativeInst': 4294967295,
    'defaultClipIDAudio': 4294967295,
    'defaultClipIDMidi': 4294967295,
    'defaultGridID': 4294967295,
    'lastSendOnFaderInst': 0,
    'defaultColorDrummerTrack': 76,
    'defaultColorInstTrack': 9,
    'defaultColorAudioTrack': 16,
    'tronFlags': 19,
    'mMemChangeEventsOnly': 0,
    'editorFlags': 0,
    'userEditedFlags': 3,
    'freeRecordingExportModeAddFile': 0,
    'freeRecordingExportMode': 2,
    'trackAlternativesFolderID': 12,
    '_firstGAUDIOOUT': 72,
    '_rightACSGindex': 0,
    'createdWithApp': 0,
    'createdWithSongVersion': 2512,
    'freeTempoRecordingOptions': 0,
    'projectNotesID': 0,
    'missingUserAudioFilesCount': 0,
    'mMemChangeCount': 0,
    'songEncoding': 0,
    'mChangeLengthFactor': 0,
    'mReadFromVersion': 0,
    'MORESEQPARS': <logicparse.chunks.MORESEQPARS object at 0x102dfaf90>,
    'songEndBeforeRecordStart': 0,
    'currentUserInteractionID': 0,
    'mUUID': UUID('36c40474-55d5-11f1-a3cc-7eec5369603f'),
    'currentTakeOrCompID': 0,
    'noteRepeatVersion': 2,
    'enabledFlags': 0,
    'modSourceEnabledFlags': 0,
    'rate': 11,
    'rateModSource': 1,
    'rateModSourceMin': 11,
    'rateModSourceMax': 17,
    'noteValueExtension': 1,
    'velocity': 0,
    'velAdd': 0,
    'velocityModSource': 255,
    'velocityModSourceMin': 1,
    'velocityModSourceMax': 127,
    'velocityModSourceMinRel': 0,
    'velocityModSourceMaxRel': 32,
    'gate': 90,
    'gateModSource': 254,
    'gateModSourceMin': 1,
    'gateModSourceMax': 99,
    'remoteKeysLow': 12,
    'remoteKeysHigh': 36,
    'keyRemoteGateLow': 10,
    'keyRemoteGateMid': 50,
    'keyRemoteGateHigh': 90,
    'reserve': b'\x00\x00\x00\x00\x00\x00\x00\x00',
    'MORESEQPARS_2': <logicparse.chunks.MORESEQPARS object at 0x102e7e0d0>,
    'readObjectUuids': [
        <ReadObjectUuid with g: 1; seqID: 0; uuid: 36c6a0b2-55d5-11f1-98ba-2da2ebbf9ad4>,
        ...
    ],
    'readObjectModDates': [
        <ReadObjectModDate with g: 1; seqID: 0; modDate: 139987437660577970>,
        ...
    ]
}
```

Look at the code if you want to test it out, I dont want to write docs for this in such an early state. (sorry lol)
