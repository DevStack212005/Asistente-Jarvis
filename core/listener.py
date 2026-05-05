import queue
import sounddevice as sd

q = queue.Queue()

def callback(indata, frames, time, status):
    q.put(bytes(indata))

def start_stream():
    stream = sd.RawInputStream(
        samplerate=16000,
        blocksize=8000,
        dtype="int16",
        channels=1,
        callback=callback
    )
    stream.start()
    return stream