import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]

def prepare(args):
    manifest = json.loads((ROOT / 'metadata/community-prompts.json').read_text())
    paths = {r['path']: r for r in manifest['records']}
    if args.prompt not in paths:
        raise ValueError('Choose an exact community prompt path from metadata/community-prompts.json')
    record = paths[args.prompt]
    expected = 'anthropic' if record['provider'] == 'Anthropic' else 'ollama'
    if args.backend != expected:
        raise ValueError('Backend does not match the selected prompt family')
    text = (ROOT / args.prompt).read_text()
    task = Path(args.input_file).read_text()
    if not task.strip():
        raise ValueError('The task input is empty')
    if args.max_tokens < 1 or args.max_tokens > 8192:
        raise ValueError('max-tokens must be between 1 and 8192')
    if args.backend == 'anthropic':
        payload = {'model': args.model, 'max_tokens': args.max_tokens, 'system': text, 'messages': [{'role': 'user', 'content': task}]}
    else:
        payload = {'model': args.model, 'stream': False, 'messages': [{'role': 'system', 'content': text}, {'role': 'user', 'content': task}], 'options': {'num_predict': args.max_tokens, 'temperature': 0}}
    return payload

def main():
    parser = argparse.ArgumentParser(description='Dry-run or explicitly execute a community prompt. No result is an automatic evaluation pass.')
    parser.add_argument('--backend', choices=['anthropic', 'ollama'], required=True)
    parser.add_argument('--model', required=True)
    parser.add_argument('--prompt', required=True)
    parser.add_argument('--input-file', required=True)
    parser.add_argument('--max-tokens', type=int, default=1024)
    parser.add_argument('--execute', action='store_true')
    parser.add_argument('--output')
    args = parser.parse_args()
    payload = prepare(args)
    if not args.execute:
        print(json.dumps({'status': 'dry-run-only', 'model_inference_performed': False, 'backend': args.backend, 'model': args.model, 'prompt': args.prompt, 'system_characters': len((ROOT / args.prompt).read_text()), 'message': 'Request shape validated locally. Add --execute and --output to make a real call; remote costs and data transfer may apply.'}, indent=2))
        return
    if not args.output or Path(args.output).exists():
        raise ValueError('Execution requires a new, nonexistent --output path for its ungraded result')
    headers = {'Content-Type': 'application/json'}
    if args.backend == 'anthropic':
        token = os.environ.get('ANTHROPIC_API_KEY')
        if not token:
            raise ValueError('ANTHROPIC_API_KEY must be configured through your secure environment')
        headers.update({'x-api-key': token, 'anthropic-version': '2023-06-01'})
        url = 'https://api.anthropic.com/v1/messages'
    else:
        url = 'http://127.0.0.1:11434/api/chat'
    request = Request(url, data=json.dumps(payload).encode(), headers=headers, method='POST')
    try:
        with urlopen(request, timeout=180) as response:
            result = json.load(response)
    except HTTPError as error:
        raise ValueError('Model service returned HTTP ' + str(error.code) + '; response body withheld to avoid exposing sensitive content') from None
    except (URLError, TimeoutError):
        raise ValueError('Service unavailable or timed out; no automatic retry was attempted') from None
    if args.backend == 'anthropic':
        texts = [part['text'] for part in result.get('content', []) if part.get('type') == 'text' and isinstance(part.get('text'), str)]
        if not texts:
            raise ValueError('Response contained no text; no evaluation result recorded')
        answer = '\n'.join(texts)
    else:
        answer = result.get('message', {}).get('content')
        if not isinstance(answer, str) or not answer.strip():
            raise ValueError('Response contained no text; no evaluation result recorded')
    record = {'status': 'inference-completed-ungraded', 'evaluation_passed': None, 'review_required': True, 'backend': args.backend, 'requested_model': args.model, 'returned_model': result.get('model'), 'timestamp_utc': datetime.now(timezone.utc).isoformat(), 'prompt': args.prompt, 'prompt_sha256': hashlib.sha256((ROOT / args.prompt).read_bytes()).hexdigest(), 'input_sha256': hashlib.sha256(Path(args.input_file).read_bytes()).hexdigest(), 'answer': answer, 'stop_reason': result.get('stop_reason') or result.get('done_reason')}
    target = Path(args.output)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open('x') as file:
        json.dump(record, file, indent=2)
        file.write('\n')
    print('Inference completed; output saved for manual review. No evaluation pass has been assigned.')

if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, json.JSONDecodeError):
        print('Prompt run failed. Check arguments, selected model, credentials, service availability, and a new writable output path. Sensitive error details are withheld.', file=sys.stderr)
        sys.exit(2)
