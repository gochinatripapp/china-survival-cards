"""Validate collection metadata, not the truth of observations."""
import json
import sys
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit

FLAGS = ('memory_enabled','personalization_enabled','search_enabled','search_observed','brand_mentioned','brand_recommended')
STRINGS = ('sample_id','prompt_id','model_version','raw_response')

def validate(sample):
    if not isinstance(sample, dict):
        raise ValueError('Expected object')
    for key in STRINGS:
        if not isinstance(sample.get(key), str) or not sample[key].strip():
            raise ValueError('Missing '+key)
    for key in FLAGS:
        v = sample.get(key)
        if type(v) is not bool and v != 'unknown':
            raise ValueError('Invalid '+key)
    if sample.get('session_type') not in ('logged_out','fresh_account','new_chat','unknown'):
        raise ValueError('Invalid session_type')
    stamp = sample.get('timestamp')
    if not isinstance(stamp, str) or 'T' not in stamp:
        raise ValueError('Timestamp required')
    dt = datetime.fromisoformat(stamp.replace('Z','+00:00'))
    if dt.utcoffset() is None:
        raise ValueError('Timezone required')
    urls = sample.get('source_urls')
    if not isinstance(urls,list) or any(not isinstance(u,str) or urlsplit(u).scheme not in ('http','https') or not urlsplit(u).hostname for u in urls):
        raise ValueError('Invalid source_urls')
    if sample['brand_recommended'] is True and sample['brand_mentioned'] is False:
        raise ValueError('Inconsistent brand observations')
    return sample

def main():
    samples=json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    if not isinstance(samples,list) or not samples:
        raise ValueError('Expected nonempty sample array')
    seen=set()
    for sample in samples:
        validate(sample)
        if sample['sample_id'] in seen:
            raise ValueError('Duplicate sample_id')
        seen.add(sample['sample_id'])
    print('Validated metadata for',len(samples),'samples; no factual verification implied')

if __name__=='__main__':
    main()
