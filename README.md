# Logicparse

A parser for Logic Pro X's files.

For now it can only parse the `Song` and the `MSeq` chunks and I dont even know how reliable, but it does it.
You can write data but thats extremely buggy.

Big thanks to fastfourier666s [cigol](https://gitlab.com/fastfourier666/cigol) for being very helpful at the start (even though everything in this repo is by me).  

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

project = logicparse.Project("myproject.logicx") # you can also put in the ProjectData file directly like "myproject.logicx/
with logicparse.Project("myproject.logicx") as project: # you can also put in the ProjectData file directly like "myproject.logicx/Alternatives/000/ProjectData"
    print(project.file)
```

output:

```python
Container: 
    header = Container: 
        magic = b'#G\xc0\xab' (total 4)
        songVersion = 2512
        mFileVersion = 3
        metaData = Container: 
            mSize = 4
            mVersion = 1
            mPointerSize = 8
        mCompleteSize = 253243
    songChunk = Container: 
        ident = u'Song' (total 4)
        chunkVersion = 6
        pGroup = 4294967295
        seqID = 4294967295
        subIndex = 4294967295
        subIndex2 = 4294967295
        mSize = 2
        mVersion = 2
        mChunkDataSize = 21396
        data = Container: 
            FVARS = ListContainer: 
                Container: 
                    songmagic = b'#G\xc0\xab' (total 4)
                    gerdversion = 2512
                    chrisversion = 24
                    clemensversion = 17
                    flags0 = 0
                    mystart = 0
                    mroot = 4
                    fTimeRepos = 1
                    OffOpt = 37
                    marqueeTop = 0
                    marqueeBottom = 0
                    AutoFolder = 8
                    dongle5Kopie_DISABLED = 0
                    rcLeftSource = 0
                    rcRightSource = 0
                    rcLeftDest = 0
                    rcRightDest = 0
                    rcflags1 = 0
                    rcStep = 3
                    mTrackChordMode = 0
                    rcDestTempo = 0
                    rcTempoLow = 0
                    rcTempoHigh = 0
                    smpteViewOffset = 0
                    recColor = 0
                    dthruinst = 104
                    AutoOffInst = 0
                    smpteSamples = 0
                    MinTempo = 1200000
                    referenceTempo = 1200000
                    playPreroll = 80
                    recPreroll = 0
                    marqueeIndex = 4294967295
                    videoOutput = 0
                    videoMode = 0
                    videoSoundMode = 0
                    videoOutFlags = 0
                    projectFlags = 1
                    projectFlags2 = 0
                    songFlags = 0
                    mCondTrackProtected = 0
                    chordNum = 0
                    markerNum = 0
                    panLaw = 2
                    playPrerollEnabled = 1
                    clipLengthFlags = 0
                    maPostFadeTime = 0
                    tiFlags = 3
                    tiStep = 3
                    tiCountin = 4
                    tiCurrCountin = 0
                    tiResponse = 4
                    tiMaxChange = 40
                    tiDiscrimination = 0
                    tiPre = 0
                    tiPost = 0
                    tiWindow = 3840
                    clutch = 0
                    readOrWriteVar = 0
                    songViewFlags = 0
                    fplay = 0
                    fdisplay = 0
                    fpause = 0
                    fhdrec = 0
                    frec = 0
                    fReplaceMode = 0
                    fsolo = 0
                    fRecFlags = 0
                    fnomin = 4
                    fdenom = 2
                    fformat = 7
                    fsmpformat = 1
                    fcycle = 0
                    fpunch = 0
                    fistsync = 0
                    fsollsync = 8
                    ftempo = 1200000
                    aftersmp = 0
                    wseqpage = 1
                    undoFlags = 0
                    fvarsize = 664
                    infilter = 0
                    edited = 0
                    settingpage = 0
                    clickopt = 25
                    midiopt = 8
                    syncopt = 3
                    recopt = 2
                    lastseq = 0
                    lastseqContent = 0
                    songUniqueId = 0
                    countin = 1
                    nachmode = 0
                    vonindex = 0
                    nachindex = 0
                    recInterval = 0
                    nachAnzahl = 0
                    nachFlags = 0
                    nachQuajob = 1
                    chaseStatus = 896
                    chaseOpt = 0
                    chaseAndRecReserve = 0
                    clockoutcha = 0
                    clockoutdriver = 0
                    mtcoutcha = 0
                    mtcoutdriver = 64
                    bankformat = 0
                    tempoNum = 0
                    mixerassigns = ListContainer: 
                        7
                        10
                        91
                        93
                        74
                        71
                        5
                        0
                    mtcValidate = 0
                    clockDelayTicks = 0
                    clockoutcha2 = 0
                    clockoutdriver2 = 0
                    virtInstFlags = 1
                    audioMixerflags = 56
                    countinOption = 0
                    signNum = 0
                    sampleRate = 63660
                    caliSampleRate = 63660
                    poolSortFirst = 65535
                    poolExpand = 0
                    poolView = 0
                    poolMuster = 0
                    poolInfo = 138
                    poolLenTime = 0
                    poolPlay = 0
                    feederRangeMultiplier = 1
                    audioFlags = 229
                    sollclock = 164926744166400
                    istclock = 164926744166400
                    marqueeLeft = 0
                    marqueeRight = 0
                    smpteViewOffsetBar = 0
                    recleft = 4611686014132420608
                    recright = 0
                    playPostroll = 0
                    recPostroll = 0
                    songstart = 0
                    songende = 2275989069496320
                    playstart = 164926744166400
                    leftl = 164926744166400
                    rightl = 230897441832960
                    punchin = 181419418583040
                    punchout = 214404767416320
                    upbeat = 148434069749760
                    nachclock = 0
                    tmprecpatt = 0
                    tmprectrack = 0
                    mEnvAutosizePending = 1
                    mTempoScaleEnabled = 0
                    mTempoScale = 1065353216
                    mVarispeedMode = 0
                    mVarispeedUnit = 0
                    mEnvAutosizePendingLayer = 65535
                    mLocatePos = 164926744166400
                    mLocatePosNonStart = 164860773531648
                    mStepInputLength = 0
                    mStepInputGatePercent = 0
                    mStartPos = 164794802896896
                    syncopt_destination1 = 131
                    syncopt_destination2 = 128
                    mMidiClockPatternBars = 1
                    clickOptSmartTempo = 0
                    countinSmartTempo = 0
                    mMidiClockStartPos = 0
                    clockDelayMicroseconds = 0
                    clockDelayMicroseconds2 = 0
                    mLLGroups = ListContainer: 
                        ListContainer: 
                            Container: 
                                mLL1 = 144
                                mLL2 = 392989474816
                            Container: 
                                mLL1 = 9871890383196127296
                                mLL2 = 4294967296
                        ListContainer: 
                            Container: 
                                mLL1 = 144
                                mLL2 = 362669080576
                            Container: 
                                mLL1 = 9871890383196127296
                                mLL2 = 4294967296
                        ListContainer: 
                            Container: 
                                mLL1 = 144
                                mLL2 = 375673257984
                            Container: 
                                mLL1 = 9871890383196127296
                                mLL2 = 4294967296
                        ListContainer: 
                            Container: 
                                mLL1 = 144
                                mLL2 = 207165063168
                            Container: 
                                mLL1 = 9871890383196127296
                                mLL2 = 4294967296
                    arrMarkerNum = 0
                    mThreadSafeCurrentSignKeyEnh = 2
                    globalHarmonyFolderID = 16
                Container: 
                    songmagic = b'#G\xc0\xab' (total 4)
                    gerdversion = 2512
                    chrisversion = 24
                    clemensversion = 0
                    flags0 = 0
                    mystart = 0
                    mroot = 4
                    fTimeRepos = 0
                    OffOpt = 0
                    marqueeTop = 0
                    marqueeBottom = 0
                    AutoFolder = 0
                    dongle5Kopie_DISABLED = 0
                    rcLeftSource = 0
                    rcRightSource = 0
                    rcLeftDest = 0
                    rcRightDest = 0
                    rcflags1 = 0
                    rcStep = 3
                    mTrackChordMode = 0
                    rcDestTempo = 0
                    rcTempoLow = 0
                    rcTempoHigh = 0
                    smpteViewOffset = 0
                    recColor = 0
                    dthruinst = 0
                    AutoOffInst = 0
                    smpteSamples = 172800000
                    MinTempo = 0
                    referenceTempo = 0
                    playPreroll = 0
                    recPreroll = 0
                    marqueeIndex = 4294967295
                    videoOutput = 0
                    videoMode = 0
                    videoSoundMode = 0
                    videoOutFlags = 0
                    projectFlags = 0
                    projectFlags2 = 0
                    songFlags = 0
                    mCondTrackProtected = 0
                    chordNum = 0
                    markerNum = 0
                    panLaw = 2
                    playPrerollEnabled = 1
                    clipLengthFlags = 0
                    maPostFadeTime = 0
                    tiFlags = 0
                    tiStep = 0
                    tiCountin = 0
                    tiCurrCountin = 0
                    tiResponse = 0
                    tiMaxChange = 0
                    tiDiscrimination = 0
                    tiPre = 0
                    tiPost = 0
                    tiWindow = 0
                    clutch = 0
                    readOrWriteVar = 0
                    songViewFlags = 0
                    fplay = 0
                    fdisplay = 0
                    fpause = 0
                    fhdrec = 0
                    frec = 0
                    fReplaceMode = 0
                    fsolo = 0
                    fRecFlags = 0
                    fnomin = 4
                    fdenom = 2
                    fformat = 7
                    fsmpformat = 1
                    fcycle = 0
                    fpunch = 0
                    fistsync = 0
                    fsollsync = 8
                    ftempo = 1200000
                    aftersmp = 0
                    wseqpage = 1
                    undoFlags = 0
                    fvarsize = 664
                    infilter = 0
                    edited = 2
                    settingpage = 0
                    clickopt = 25
                    midiopt = 8
                    syncopt = 3
                    recopt = 2
                    lastseq = 0
                    lastseqContent = 0
                    songUniqueId = 0
                    countin = 1
                    nachmode = 0
                    vonindex = 0
                    nachindex = 0
                    recInterval = 0
                    nachAnzahl = 0
                    nachFlags = 0
                    nachQuajob = 1
                    chaseStatus = 896
                    chaseOpt = 0
                    chaseAndRecReserve = 0
                    clockoutcha = 0
                    clockoutdriver = 0
                    mtcoutcha = 0
                    mtcoutdriver = 64
                    bankformat = 0
                    tempoNum = 0
                    mixerassigns = ListContainer: 
                        7
                        10
                        91
                        93
                        74
                        71
                        5
                        0
                    mtcValidate = 0
                    clockDelayTicks = 0
                    clockoutcha2 = 0
                    clockoutdriver2 = 0
                    virtInstFlags = 1
                    audioMixerflags = 56
                    countinOption = 0
                    signNum = 0
                    sampleRate = 63660
                    caliSampleRate = 63660
                    poolSortFirst = 65535
                    poolExpand = 0
                    poolView = 0
                    poolMuster = 0
                    poolInfo = 138
                    poolLenTime = 0
                    poolPlay = 0
                    feederRangeMultiplier = 1
                    audioFlags = 229
                    sollclock = 164926744166400
                    istclock = 164926744166400
                    marqueeLeft = 0
                    marqueeRight = 0
                    smpteViewOffsetBar = 0
                    recleft = 4611686014132420608
                    recright = 0
                    playPostroll = 0
                    recPostroll = 0
                    songstart = 0
                    songende = 2275989069496320
                    playstart = 164926744166400
                    leftl = 164926744166400
                    rightl = 230897441832960
                    punchin = 181419418583040
                    punchout = 214404767416320
                    upbeat = 148434069749760
                    nachclock = 0
                    tmprecpatt = 0
                    tmprectrack = 0
                    mEnvAutosizePending = 1
                    mTempoScaleEnabled = 0
                    mTempoScale = 1065353216
                    mVarispeedMode = 0
                    mVarispeedUnit = 0
                    mEnvAutosizePendingLayer = 65535
                    mLocatePos = 164926744166400
                    mLocatePosNonStart = 164860773531648
                    mStepInputLength = 0
                    mStepInputGatePercent = 0
                    mStartPos = 164794802896896
                    syncopt_destination1 = 131
                    syncopt_destination2 = 128
                    mMidiClockPatternBars = 1
                    clickOptSmartTempo = 0
                    countinSmartTempo = 0
                    mMidiClockStartPos = 0
                    clockDelayMicroseconds = 0
                    clockDelayMicroseconds2 = 0
                    mLLGroups = ListContainer: 
                        ListContainer: 
                            Container: 
                                mLL1 = 144
                                mLL2 = 392989474816
                            Container: 
                                mLL1 = 9871890383196127296
                                mLL2 = 4294967296
                        ListContainer: 
                            Container: 
                                mLL1 = 144
                                mLL2 = 362669080576
                            Container: 
                                mLL1 = 9871890383196127296
                                mLL2 = 4294967296
                        ListContainer: 
                            Container: 
                                mLL1 = 144
                                mLL2 = 375673257984
                            Container: 
                                mLL1 = 9871890383196127296
                                mLL2 = 4294967296
                        ListContainer: 
                            Container: 
                                mLL1 = 144
                                mLL2 = 207165063168
                            Container: 
                                mLL1 = 9871890383196127296
                                mLL2 = 4294967296
                    arrMarkerNum = 0
                    mThreadSafeCurrentSignKeyEnh = 2
                    globalHarmonyFolderID = 16
            print = b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'... (truncated, total 120)
            printvalid = 0
            IntelConverted = 0
            old_windows = 0
            winhidden = 0
            clockOutDrivers = b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00' (total 16)
            appleLoopRenderQuality = 1
            freeRecordingResolution = 0
            numActiveMidiClockOutputs = 1
            freeRecording_followTempo_dragged = 0
            selBasedFlags = 0
            selBasedGainOption = 0
            freeRecordingFlags = 0
            lastSavedWithApp = 0
            premiumFlags = 0
            editedStateLocked = 0
            libraryFocus = 0
            rightACS = 0
            tempFlags = 0
            lastSavedWithSongVersion = 2512
            fNeedsCompile = 0
            fCompileBlocked = 0
            savedCompileState = 0
            generalSettings = 16
            sendMidiClock = 0
            midiClockAutoCompensate = 0
            sendMidiTimeCode = 0
            sendMidiMachineControl = 0
            defaultMarkerColor = 0
            defaultColorPatternTrack = 19
            clockDelayMicroseconds = ListContainer: 
                0
                0
                0
                0
                0
                0
                0
                0
                0
                0
                0
                0
                0
                0
                0
                0
            defaultClipIDGenerativeInst = 4294967295
            defaultClipIDAudio = 4294967295
            defaultClipIDMidi = 4294967295
            defaultGridID = 4294967295
            lastSendOnFaderInst = 0
            defaultColorDrummerTrack = 76
            defaultColorInstTrack = 9
            defaultColorAudioTrack = 16
            tronFlags = 19
            mMemChangeEventsOnly = 0
            editorFlags = 0
            userEditedFlags = 3
            freeRecordingExportModeAddFile = 0
            freeRecordingExportMode = 2
            trackAlternativesFolderID = 12
            createdWithApp = 0
            createdWithSongVersion = 2512
            freeTempoRecordingOptions = 0
            projectNotesID = 0
            missingUserAudioFilesCount = 0
            mMemChangeCount = 0
            songEncoding = 0
            mChangeLengthFactor = 0
            mReadFromVersion = 0
            MORESEQPARS = Container: 
                SEQPARS = Container: 
                    parqua = 0
                    scorequant = 21504
                    scorestyle = 0
                    parhear = 0
                    parsee = 4
                    hyperstyle = 0
                    QUAMOD = Container: 
                        qSwing = 0
                        qSmear = 0
                        qStrengthAndAntiFlam = 0
                        qRange = 0
                        qVeloc = 0
                        qLength = 0
                    mParDelay = 0
                    extendedFlags = 0
                    parpriority = 0
                    parkey = 0
                    parprg = 0
                    parbank = 0
                    parvolume = 0
                mLLGroup = Container: 
                    mLL1 = 9945636827094320640
                    mLL2 = 0
                parseqno = 0
                audioGain10 = 0
                audioGain = 0
                frozen = 0
                audioFadeInLength = 0
                audioFadeOutLength = 0
                parselected = 0
                audioFadeOutType = 0
                audioFadeInCurve = 0
                audioFadeOutCurve = 0
                audioFadeInOutStyle = 0
            songEndBeforeRecordStart = 0
            currentUserInteractionID = 0
            mUUID = 36c40474-55d5-11f1-a3cc-7eec5369603f
            currentTakeOrCompID = 0
            noteRepeatVersion = 2
            enabledFlags = 0
            modSourceEnabledFlags = 0
            rate = 11
            rateModSource = 1
            rateModSourceMin = 11
            rateModSourceMax = 17
            noteValueExtension = 1
            velocity = 0
            velAdd = 0
            velocityModSource = 255
            velocityModSourceMin = 1
            velocityModSourceMax = 127
            velocityModSourceMinRel = 0
            velocityModSourceMaxRel = 32
            gate = 90
            gateModSource = 254
            gateModSourceMin = 1
            gateModSourceMax = 99
            remoteKeysLow = 12
            remoteKeysHigh = 36
            keyRemoteGateLow = 10
            keyRemoteGateMid = 50
            keyRemoteGateHigh = 90
            reserve = b'\x00\x00\x00\x00\x00\x00\x00\x00' (total 8)
            MORESEQPARS_2 = Container: 
                SEQPARS = Container: 
                    parqua = 0
                    scorequant = 0
                    scorestyle = 0
                    parhear = 0
                    parsee = 4
                    hyperstyle = 0
                    QUAMOD = Container: 
                        qSwing = 0
                        qSmear = 0
                        qStrengthAndAntiFlam = 0
                        qRange = 0
                        qVeloc = 0
                        qLength = 0
                    mParDelay = 0
                    extendedFlags = 0
                    parpriority = 0
                    parkey = 0
                    parprg = 0
                    parbank = 0
                    parvolume = 0
                mLLGroup = Container: 
                    mLL1 = 9945636827094320640
                    mLL2 = 0
                parseqno = 0
                audioGain10 = 0
                audioGain = 0
                frozen = 0
                audioFadeInLength = 0
                audioFadeOutLength = 0
                parselected = 0
                audioFadeOutType = 0
                audioFadeInCurve = 0
                audioFadeOutCurve = 0
                audioFadeInOutStyle = 0
            readObjectUuids = ListContainer:
                ...
```

Look at the code if you want to test it out, I dont want to write docs for this in such an early state. (sorry lol)
