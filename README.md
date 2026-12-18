# Piano practice

A browser piano practice app, built one piece at a time.

## Mic test (`/mic-test`)

Play a piano or keyboard into the mic and see which notes the browser hears on an 88-key keyboard.

- **Single notes:** [pitchy](https://github.com/ianprime0509/pitchy) (McLeod pitch method), instant.
- **Chords:** Spotify's [Basic Pitch](https://github.com/spotify/basic-pitch-ts) model on a rolling 1.5 s window, with a short lag.
- **USB MIDI:** exact key reading with the Web MIDI API (Chrome, Edge, Firefox; not Safari).
- **Upload:** transcribe a recording.
- **Target practice** and a **mic vs. MIDI score** to judge accuracy.

The mic only works over https, so open it from GitHub Pages, not as a local file.

### Rebuilding the libraries

```
cd build
npm install
npm run build:lib
python3 pack-model.py node_modules/@spotify/basic-pitch/model ../mic-test/model.js
```

## Next

1. On-screen keyboard player that loads MusicXML (sheet music) and plays it.
2. Play-along mode that checks your notes against the score.
