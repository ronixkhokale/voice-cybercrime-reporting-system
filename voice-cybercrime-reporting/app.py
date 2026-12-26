import argparse
from getpass import getpass
from classifier import train, classify
from storage import open_store

def main():
    parser = argparse.ArgumentParser(description='Local cybercrime reporting research demo')
    sub = parser.add_subparsers(dest='command', required=True)
    submit = sub.add_parser('submit')
    submit.add_argument('--audio', help='Optional audio file; requires Whisper and FFmpeg')
    status = sub.add_parser('status')
    status.add_argument('id')
    args = parser.parse_args()
    store = open_store()
    if args.command == 'status':
        print(store.status(args.id) or 'Not found')
        return
    if args.audio:
        from speech_to_text import transcribe
        text = transcribe(args.audio)
        print('Transcript (visible locally):', text)
        if input('Store this transcript? [y/N] ').strip().lower() != 'y':
            return
    else:
        text = getpass('Enter synthetic complaint (hidden): ')
    if not text.strip():
        parser.error('Empty complaint')
    category, score = classify(text, train())
    print('Suggested category:', category, f'(uncalibrated score {score:.2f})')
    print('Tracking ID:', store.submit(text, category))

if __name__ == '__main__':
    main()
