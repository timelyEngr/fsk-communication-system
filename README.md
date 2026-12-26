# Binary FSK communication system

How well can a receiver recover data when the waveform is difficult to recognize by eye? This discrete-time signals course project uses two matched filters to recover bits from a noisy signal.

[View the notebook and its seven original plots](project_part4.ipynb)

## What the simulation shows

- **Four-bit test.** At 10 dB the receiver recovered all four bits despite visible noise. At 0 dB it missed one bit in the saved run.
- **Text test.** At 11 dB, 16 of 30 messages arrived intact. At 12 dB, 21 of 30 arrived intact. The same 120-bit UTF-8 message was transmitted in each trial.

The receiver compares the signal with two known tones over each bit interval. The notebook explains the channel's noise convention and assumes synchronized timing and phase. These counts describe one saved simulation. Rerunning the notebook generates new noise.

## Run locally

Keep [fsk.py](fsk.py) beside the notebook. It contains the bit conversion and transmitter functions. The notebook contains the receiver, channel, checks and experiments.

From this folder in a Python environment, run

```bash
python -m pip install -r requirements.txt
jupyter lab project_part4.ipynb
```

Run the cells in order. The optional audio cell plays the simulated tones. Start with low playback volume.
