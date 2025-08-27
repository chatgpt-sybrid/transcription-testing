from faster_whisper import WhisperModel
import sys
import re

def split_sentences(text):
    # Split by ., ?, ! while keeping punctuation
    sentences = re.split(r'(?<=[.?!])\s+', text.strip())
    # Remove empties
    return [s.strip() for s in sentences if s.strip()]

def transcribe_audio(file_path):
    model = WhisperModel("small", device="cpu", compute_type="int8")

    print(f"Translating {file_path} to English...\n")

    segments, info = model.transcribe(
        file_path,
        beam_size=5,
        task="translate"   # Always translate to English
    )

    print("Detected original language:", info.language)
    print("\n--- English Transcript ---\n")

    transcript_lines = []

    for segment in segments:
        # Split each Whisper segment into sentences
        sentences = split_sentences(segment.text)
        for sentence in sentences:
            line = f"{sentence}"
            print(line)
            transcript_lines.append(line)

    # Join all sentences line by line
    return "\n".join(transcript_lines)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python transcriber.py <audiofile>")
        sys.exit(1)

    audio_file = sys.argv[1]
    text = transcribe_audio(audio_file)

    with open("transcript.txt", "w", encoding="utf-8") as f:
        f.write(text)

    print("\n✅ English transcript saved to transcript.txt")
