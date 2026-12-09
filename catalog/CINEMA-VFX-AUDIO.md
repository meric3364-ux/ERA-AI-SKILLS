# ERA Cinema: VFX, editorial interchange and sound

These are pinned source references, not installed runtimes or production certifications. A source SHA is for traceability; stage a supported build before real work. No sound, film footage, plugin binaries or model weights are bundled.

| Project at inspected revision | Role | License or production gate |
| --- | --- | --- |
| [CGWire VFX Pipeline](https://github.com/cgwire/awesome-cg-vfx-pipeline/blob/639565bc555ede2e2cfa6df0800bd616b1935235/README.md) | discovery | CC BY-SA 3.0 list; linked projects have separate licenses. |
| [VFX Sauce](https://github.com/JathavanSriram/vfx-sauce/blob/9895f6136f3fb324c4666ecac96ea048b0741355/README.md) | discovery | No license confirmed for the list; link only. |
| [Awesome Audiovisual](https://github.com/awelist/awesome-audiovisual/blob/ac66f3418be3ebc5f5ea85f2015731b4a58e5f0e/README.md) | discovery | README licensing badge and link disagree; link only. |
| [Natron](https://github.com/NatronGitHub/Natron/blob/5a7545c424d7eaeb827a589f3479c8d62cbb34af/README.md) | compositing | GPL-2.0-or-later; check plugin and packaging terms separately. |
| [EffectCraft](https://github.com/storytold/effectcraft/blob/bed5d8d7d048c1b1d8399459cbc8f2bf1e1b3a16/README.md) | compositing | MIT OR Apache-2.0 code; attribution and branding terms are separate. |
| [EZ-CorridorKey](https://github.com/edenaion/EZ-CorridorKey/blob/6ee2a32cf60ef266ab8c27dd7f2351812f4898be/README.md) | restricted | Upstream advertises CC BY-NC-SA 4.0; hold commercial use pending written clearance for code and weights. |
| [ntsc-rs](https://github.com/ntsc-rs/ntsc-rs/blob/54c6e8e07226ea8c9560698cfa81039c5728d3bb/README.md) | plugin | Check the selected release and plugin components before redistribution. |
| [OpenDubStage](https://github.com/gothicpixie/opendubstage/blob/1098a4224a182528ad878fe3ec766cb72aefa498/README.md) | audio-tool | Apache-2.0 code; optional models and providers need separate review. |
| [SoundBot](https://github.com/Huckrick/SoundBot/blob/5d15f3b3577641fcf3699ce8b1ab1865f495ed7b/README.md) | audio-tool | GPL-3.0-or-later; fonts, external libraries and recordings have separate terms. |
| [Soundza](https://github.com/soundza/free-sound-effects-api/blob/1f3415a87eb042590ffab8e525dc790845670619/README.md) | external-service | MIT examples only; provider asset terms apply; do not assume CC0, unrestricted redistribution or AI training rights. |
| [FUN SFX](https://github.com/bryllim/fun-sfx/blob/108dc93aab8ccc12dc69660558aa48b35fc6714c/README.md) | rights-hold | MIT code/docs; bundled recording rights explicitly unverified. |
| [OpenVDB](https://github.com/AcademySoftwareFoundation/openvdb/blob/90212f3554cfb12f8ba87060ffeb39ea336b0471/README.md) | interchange | Apache-2.0 at the pinned source; review separate dependencies. |
| [OpenEXR](https://github.com/AcademySoftwareFoundation/openexr/blob/f995eb39a84f5b57dd2e817733a78620fc26eb94/README.md) | interchange | BSD-3-Clause. |
| [OpenTimelineIO](https://github.com/AcademySoftwareFoundation/OpenTimelineIO/blob/802d79bf2d924c846d37e131fca35e8b2d0b270e/README.md) | interchange | Apache-2.0; validate each adapter and editorial feature separately. |
| [OpenColorIO](https://github.com/AcademySoftwareFoundation/OpenColorIO/blob/22dd9c4faa0d1b7cfb3d64d1a6e9cb454acc6cfd/README.md) | interchange | BSD-3-Clause code; config, LUT and bundled data terms can differ. |

## Discovery only

[Visual effects](https://github.com/topics/vfx), [sound effects APIs](https://github.com/topics/sound-effects-api), [audio post-production](https://github.com/topics/audio-post-production), and [SFX libraries](https://github.com/topics/sfx-library) are changing search indexes, not trusted suppliers or licenses. Follow individual projects and validate each artifact.

## First pass for ERA Cinema Factory

- **Picture:** one plate, one composite, one EXR sequence. Start with Natron and a versioned OpenColorIO config; optional VDB only for shots that need volume exchange.
- **Editorial:** round-trip a 15–30 second sample through the intended OTIO adapters; compare cuts, handles, metadata and relinking.
- **Sound:** use OpenDubStage on a short dialogue scene with cleared effects, then listen and verify sync, intelligibility, loudness and true peak. Keep an immutable cue/license ledger.
- **Stage only:** benchmark EffectCraft and ntsc-rs separately; no assumption that either runs on Vast.ai or inside editing software without testing. Keep desktop OpenFX and Adobe plugins on their documented hosts.
- **Rights hold:** EZ-CorridorKey does not enter commercial production on the noncommercial terms observed here. FUN SFX bundled audio is excluded. [Soundza license](https://soundza.com/license) controls provider sounds; confirm terms per use (including limits on standalone redistribution/training) and don't connect credentials or MCP implicitly.

## Discovery and rollback

Run `python3 tools/search_skills.py era-cinema` for the ERA workflows or search upstream names, for example `python3 tools/search_skills.py --category upstream opendubstage`. OpenDubStage's eight agent skills and FUN SFX's skill are indexed, not auto-installed. No native Claude marketplace package is asserted where none was verified. Revert the integration commit to remove its catalog records; local tool installations, if later approved, are independent.
