# Voice-tests (Dalefarm3)

Dalefarm3 is a legacy warehouse voice application for Vocollect terminals. It
builds on VoiceLink's core and order-selection workflows, with experimental
overrides for picking, assignments, containers, and label printing.

## Repository layout

| Path | Purpose |
| --- | --- |
| `src/main.py` | VoiceLink entry point and trigger-scanning setup |
| `src/Custom_Core/`, `src/Custom_Selection/` | Optional task overrides; importing these modules registers them |
| `voiceconfig.xml` | Vocabulary, phonetics, and application/device defaults |
| `.project`, `.pydevproject`, `.settings/` | Eclipse, PyDev, and VoiceArtisan project metadata |
| `build.xml` | Ant wrapper around VoiceArtisan's headless VAD export |
| `test.py`, `test/data/test1.xml` | Manual simulator entry point and sample host responses |
| `build/`, `export/`, `temp/` | Local build, export, and simulator state directories |

## Build and run

1. Use a vendor-supported installation of Eclipse with VoiceArtisan and PyDev.
   Import this checkout as an existing Eclipse project, along with **Vocollect
   VoiceLink Personal Voice Application 4.2.1**. The checked-in PyDev profile
   names the **VCE 2.0.0** interpreter. The vendor environment supplies modules
   such as `voice`, `vocollect_core`, and `core.VoiceLink`; stock CPython alone
   cannot launch the app.
2. Set the LUT (lookup) and ODR (output data record) host/port properties for
   your isolated test environment in VoiceArtisan. Both hosts default to
   `127.0.0.1` (the device or simulator itself); the default ports are
   `23456`. Do not commit site-specific settings. The HTTP and UDP features
   are disabled by default.
3. Build from VoiceArtisan or, with Apache Ant and a Java version compatible
   with that VoiceArtisan installation, run this from the checkout:

   ```sh
   ant -Declipse.root="/path/to/VoiceArtisan/eclipse" build.release
   ```

   Point `eclipse.root` at the Eclipse installation that contains the
   VoiceArtisan plug-ins and the `plugins/` directory. The target uses the
   current checkout as the project path and writes the VAD under `export/`.
4. For manual simulation, put the vendor simulator modules (including
   `mock_catalyst`), the VoiceLink dependency, and `src/` on the simulator's
   Python path. Start/configure the simulated host separately; it can use
   `test/data/test1.xml` as a sample response queue. Then run `test.py` with
   the simulator interpreter. The script launches the application but does
   not start a host server or replay dialogs automatically. The sign-on PIN
   in the fixture is test data only.

The custom overrides are disabled in `src/main.py` as checked in. Enable only
the overrides you intend to evaluate, and validate the full workflow in the
simulator and on a test terminal before deploying.

## Offline checks

From the checkout root, using Python 3:

```sh
python3 -m compileall -q src test.py
python3 -m unittest discover -s test -v
```

These checks cover Python syntax, basic XML and safe configuration defaults,
and the smoke runner using stubs. They do not build a VAD or validate voice
dialogs, device behavior, or the VoiceLink host protocol.

VAD/VAT builds, bytecode, and simulator state are ignored. If you need to
inspect an original export, it remains in the repository's history (for
example, `git show 281efe8:export/Dalefarm3.vad > Dalefarm3.vad`). Treat the
old packages as historical snapshots, not current builds or deployment inputs.

## Documentation

- [Wiki seed pages](wiki/Home.md) in this repository (to be published to the GitHub wiki)
- [Contributing](CONTRIBUTING.md)
- [Security policy](SECURITY.md)
- [Code of conduct](CODE_OF_CONDUCT.md)

## Licence

MIT — see [LICENSE](LICENSE).
