"""Optional local Whisper inference; model weights download on first use."""
def transcribe(path, model_name='base'):
    import whisper
    model = whisper.load_model(model_name)
    result = model.transcribe(str(path), task='translate', fp16=False)
    return result['text'].strip()
