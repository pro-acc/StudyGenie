import whisper
import json

model = whisper.load_model("large-v2")

# result = model.transcribe(audio = "audios/sample.mp3", 
#                           task = "translate", 
#                           word_timestamps=False )
# print(result)

