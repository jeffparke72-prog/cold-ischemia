#!/usr/bin/env python3
"""Cold Ischemia Foundation webinar: renders the guide's narration for every scene in webinar/script.json.

  python3 _tools/webinar-voice.py MODEL_DIR       render anything new or changed

Needs: pip install kokoro-onnx soundfile numpy (+ ffmpeg), and kokoro-v1.0.onnx + voices-v1.0.bin from
https://github.com/thewh1teagle/kokoro-onnx/releases (model-files-v1.0), saved as model.onnx and voices.bin.
Kokoro is Apache-2.0 licensed, so the audio may be used commercially.

Writes webinar/audio/<scene-id>.mp3 and webinar/audio/manifest.json (duration, 25 fps mouth envelope,
text hash) so only edited scenes are re-rendered.
"""
import hashlib, json, os, re, subprocess, sys, tempfile
import numpy as np, soundfile as sf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = os.path.join(ROOT, 'webinar')
OUT = os.path.join(W, 'audio')
SPEED, FPS, GAP = 0.9, 25, 0.42
MD = sys.argv[1] if len(sys.argv) > 1 else '/tmp/kk'
EP = sys.argv[2] if len(sys.argv) > 2 else ''   # episode date folder under webinar/episodes, e.g. 2026-12-17
if EP:
    W = os.path.join(W, 'episodes', EP)
    OUT = os.path.join(W, 'audio')

SAY = [
    (r'https?://(?:www\.)?coldischemia\.foundation/webinar/?', 'coldischemia dot foundation, slash webinar'), (r'https?://(?:www\.)?coldischemia\.foundation/?', 'coldischemia dot foundation'),
    (r'https?://(?:www\.)?', ''),
    (r'(\d)\s?%', r'\1 percent'), (r'\b1-(\d)(\d)(\d)-(\d)(\d)(\d)-(\d)(\d)(\d)(\d)\b', r'one, \1 \2 \3, \4 \5 \6, \7 \8 \9 \10'),
    (r'1-866-OPTN-411', 'one, eight six six, O P T N, four one one'), (r'\bU\.S\.', 'U.S'), (r'\bet al\b\.?', 'and colleagues'),
    (r'(\d)\s?–\s?(\d)', r'\1 to \2'), (r'\bvs\.', 'versus'), (r'\be\.g\.', 'for example'), (r'\bi\.e\.', 'that is'),
    (r'\bBMI\b', 'B M I'), (r'\bSIPAT\b', 'sigh pat'), (r'\bPSA\b', 'P S A'), (r'\bAST\b', 'A S T'), (r'\bASTS\b', 'A S T S'), (r'\bKDIGO\b', 'kay digo'),
    (r'\bMPSC\b', 'M P S C'), (r'\bDSAs\b', 'D S As'), (r'\bDSA\b', 'D S A'), (r'\bCBO\b', 'C B O'), (r'\bQMB\b', 'Q M B'), (r'\bSLMB\b', 'S L M B'),
    (r'\bKFF\b', 'K F F'), (r'\bPHS\b', 'P H S'), (r'\bJASN\b', 'J A S N'), (r'\bCJASN\b', 'C J A S N'), (r'\bAJKD\b', 'A J K D'),
    (r'\bGLP-1\b', 'G L P one'), (r'\bUSRDS\b', 'U S R D S'), (r'\bUSPSTF\b', 'U S P S T F'), (r'\bEPTS\b', 'E P T S'), (r'\bDCIS\b', 'D C I S'),
    (r'\bcPRA\b', 'C P R A'), (r'\bUNOS\b', 'you nos'), (r'\beGFR\b', 'e G F R'), (r'\bKDOQI\b', 'kay doe key'), (r'\bAHRQ\b', 'A H R Q'),
    (r'\bPBID\b', 'Part B I D'), (r'\bCKD\b', 'C K D'), (r'\bISCHEMIA-CKD\b', 'ischemia C K D'), (r'\bFAQ\b', 'F A Q'), (r'\bASN\b', 'A S N'),
    (r'\bCMS-(\d+)', r'C M S \1'), (r'\bERISA\b', 'eh risa'), (r'\bTRICARE\b', 'tri care'), (r'\bPMC(\d+)', r'P M C \1'), (r'\bGI\b', 'G I'),
    (r'\bQI\b', 'Q I'), (r'\bACA\b', 'A C A'), (r'\bAMA\b', 'A M A'), (r'\bHIV\b', 'H I V'), (r'\bFDA\b', 'F D A'), (r'\bBMC\b', 'B M C'),
    (r'\bOPTN\b', 'O P T N'), (r'\bBHOC\b', 'B H O C'), (r'\bESRD\b', 'E S R D'), (r'\bCMS\b', 'C M S'),
    (r'\bHHS\b', 'H H S'), (r'\bOIG\b', 'O I G'), (r'\bHRSA\b', 'hersa'), (r'\bDOJ\b', 'D O J'),
    (r'\bAARP\b', 'A A R P'), (r'\bFMLA\b', 'F M L A'), (r'\bHIPAA\b', 'hippa'), (r'\bNLDAC\b', 'N L D A C'),
    (r'\bMERIDIAN\b', 'Meridian'), (r'\bForm 990\b', 'Form nine ninety'), (r'regulations\.gov', 'regulations dot gov'),
    (r'\bCFR\b', 'C F R'), (r'\bDCD\b', 'D C D'), (r'\bNRP\b', 'N R P'), (r'\bKDPI\b', 'K D P I'),
    (r'\bOPOs\b', 'O P Os'), (r'\bOPO\b', 'O P O'), (r'srtr\.org', 'S R T R dot org'), (r'\bSRTR\b', 'S R T R'),
    (r'OPTNComplaints@hrsa\.gov', 'O P T N complaints at hersa dot gov'),
    (r'\bIOTA\b', 'eye oh tuh'), (r'\bKCER\b', 'K C E R'), (r'Part B-ID', 'Part B I D'), (r'\bSHIP\b', 'Ship'), (r'\bESRD Network 7\b', 'E S R D Network seven'),
]
def spoken(t):
    for a, b in SAY: t = re.sub(a, b, t)
    return t

def envelope(a, sr):
    hop = sr // FPS
    n = int(np.ceil(len(a) / hop))
    rms = np.array([np.sqrt(np.mean(a[i * hop:(i + 1) * hop] ** 2) + 1e-12) for i in range(n)])
    ref = np.percentile(rms, 95) or 1
    v = np.clip(rms / ref, 0, 1)
    v = np.convolve(v, [0.25, 0.5, 0.25], mode='same')
    return ''.join(str(int(round(x * 9))) for x in v)

def needs(ep_dir):
    """True if any scene in ep_dir/script.json has no audio or changed text."""
    S = json.load(open(os.path.join(ep_dir, 'script.json'))); voice = S.get('voice', 'af_heart')
    mp = os.path.join(ep_dir, 'audio', 'manifest.json'); man = json.load(open(mp)) if os.path.exists(mp) else {}
    for ch in S['chapters']:
        for sc in ch['scenes']:
            h = hashlib.sha1((sc.get('voice', voice) + str(SPEED) + spoken(sc['say'])).encode()).hexdigest()[:12]
            if man.get(sc['id'], {}).get('h') != h or not os.path.exists(os.path.join(ep_dir, 'audio', sc['id'] + '.mp3')):
                return True
    return False


def main():
    S = json.load(open(os.path.join(W, 'script.json')))
    voice = S.get('voice', 'af_heart')
    os.makedirs(OUT, exist_ok=True)
    mp = os.path.join(OUT, 'manifest.json')
    man = json.load(open(mp)) if os.path.exists(mp) else {}
    from kokoro_onnx import Kokoro
    k = Kokoro(os.path.join(MD, 'model.onnx'), os.path.join(MD, 'voices.bin'))
    for ch in S['chapters']:
        for sc in ch['scenes']:
            text = spoken(sc['say'])
            vv = sc.get('voice', voice)
            h = hashlib.sha1((vv + str(SPEED) + text).encode()).hexdigest()[:12]
            f = os.path.join(OUT, sc['id'] + '.mp3')
            if man.get(sc['id'], {}).get('h') == h and os.path.exists(f):
                continue
            parts, sr = [], 24000
            for sent in [x for x in re.split(r'(?<=[.?!])\s+', text) if x.strip()]:
                b, sr = k.create(sent, voice=vv, speed=SPEED, lang='en-us')
                parts += [np.asarray(b, dtype=np.float32), np.zeros(int(sr * GAP), dtype=np.float32)]
            a = np.concatenate(parts[:-1])
            pad = np.zeros(int(sr * 0.25), dtype=np.float32)
            a = np.concatenate([pad, a, pad])
            with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as t:
                sf.write(t.name, a, sr)
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', t.name, '-af', 'loudnorm=I=-16:TP=-1.5',
                            '-ac', '1', '-ar', '24000', '-b:a', '64k', f], check=True)
            os.unlink(t.name)
            man[sc['id']] = {'h': h, 'd': round(len(a) / sr, 2), 'm': envelope(a, sr)}
            json.dump(man, open(mp, 'w'), separators=(',', ':'))
            print(sc['id'], man[sc['id']]['d'], flush=True)
    ids = {sc['id'] for ch in S['chapters'] for sc in ch['scenes']}
    for k in list(man):
        if k not in ids:
            man.pop(k)
            if os.path.exists(os.path.join(OUT, k + '.mp3')): os.unlink(os.path.join(OUT, k + '.mp3'))
    json.dump(man, open(mp, 'w'), separators=(',', ':'))
    print('total minutes', round(sum(v['d'] for v in man.values()) / 60, 1))

if __name__ == '__main__':
    if MD == '--plan':   # print the episode folders that need rendering, as a JSON list (used by the GitHub workflow)
        base = os.path.join(ROOT, 'webinar', 'episodes')
        print(json.dumps(sorted(d for d in os.listdir(base) if os.path.exists(os.path.join(base, d, 'script.json')) and needs(os.path.join(base, d)))))
    else:
        main()
