#!/usr/bin/env python3
"""Turkish "what's new" notes for an airgap release (stdlib only, Windows/Linux).

Source of the summary, in order:
  1. release-notes/<tag>.md in this repo (hand-curated text), if present;
  2. an OpenAI-compatible chat endpoint, only if the NOTES_LLM_API_KEY secret is set
     (NOTES_LLM_BASE_URL / NOTES_LLM_MODEL repo variables; see release-notes/README.md);
  3. fallback: a short Turkish notice + the upstream English notes verbatim.
Any failure in 1-2 falls through to 3; this script never fails the release because of notes.

The current version's Turkish notes sit at the top of the release body. A "Önceki sürümler"
section with every older airgap package follows. Repo CHANGELOG.md is regenerated from the
same release-notes files (airgap section only; factory history is preserved).

A tag may carry a suffix, e.g. v1.1.1-markitdown: a second package of the same Hermes version with
something added (airgap-repackage.yml). It sorts right after v1.1.1 and before v1.1.2 and is written
as "v1.1.1 + markitdown"; its note is release-notes/v1.1.1-markitdown.md.

Outputs:
  --out-summary  SURUM-NOTLARI-<tag>.md (current summary + download/install footer + previous
                 versions; mail-ready)
  --out-body     full release body = notes block (between markers) + package notes
  --out-changelog  optional; rewrite the airgap section of CHANGELOG.md
  --out-title    optional; release title. Carries the version's name when the curated note has a
                 "**Sürümün adı: ...**" line

The notes are shared inside the company, so none of the outputs may link to the GitHub account that
hosts this repo: strip_account_links() removes such links and keeps their text.
"""
import argparse, json, os, re, sys, urllib.request, urllib.error

UP = 'NousResearch/hermes-agent'
START, END = '<!-- surum-notlari:start -->', '<!-- surum-notlari:end -->'
AIRGAP_START, AIRGAP_END = '<!-- airgap-changelog:start -->', '<!-- airgap-changelog:end -->'
FACTORY_START, FACTORY_END = '<!-- factory-changelog:start -->', '<!-- factory-changelog:end -->'
TR_MONTHS = ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık']
STABLE = re.compile(r'^v(\d+)\.(\d+)\.(\d+)(?:-([a-z][a-z0-9]*))?$')
# GitHub release body limit is ~125_000 characters. Fold older notes before we get close.
BODY_SOFT_LIMIT = 110_000
KEEP_EXPANDED = 3



# Install step shown in the release body's package section: the wizard, not the .bat files.
INSTALL_PKG = ('**Kurulum (intranet)**\n'
               '`HermesKurulumAsistani.exe` dosyasını zip\'in yanına koyup çalıştırın. Asistan aynı klasördeki zip\'i kendiliğinden seçmekte '
               've kurulumu ekrandan yürütmektedir. Sorun olursa özet sayfasındaki "Son güncellemeyi geri al" düğmesiyle son kurulumu geri alabilirsiniz.')
SIGNATURE_OLD = 'Not: Paket upstream imzası olmadan gelir; SHA256 yalnızca aktarım bütünlüğünü kanıtlar.'
SIGNATURE_PKG = 'Not: Paket upstream imzası olmadan gelmektedir. SHA256 yalnızca aktarım bütünlüğünü kanıtlamaktadır.'

TITLE_NAME = re.compile(r'\*\*Sürümün adı:\s*([^*\n]+?)\.?\*\*')


def strip_account_links(text, repo):
    """Drop links to the account that hosts this repo; link text and other links stay."""
    owner = re.escape(repo.split('/')[0])
    url = rf'(?:https?://)?(?:[\w-]+\.)*(?:github|githubusercontent)\.com/(?:repos/)?{owner}(?![\w-])'
    text = re.sub(rf'\[([^\]]*)\]\(\s*{url}[^)]*\)', r'\1', text, flags=re.I)
    text = re.sub(rf'<{url}[^>]*>', '', text, flags=re.I)
    text = re.sub(rf'{url}[^\s)\]>`"\']*', '', text, flags=re.I)
    return re.sub(rf'(?<![\w-])@?{owner}/', '', text, flags=re.I)


def release_name(note):
    """The version's own name from the curated note, or ''."""
    m = TITLE_NAME.search(note or '')
    return m.group(1).strip() if m else ''


def release_title(tag, note):
    name = release_name(note)
    return f'Hermes {label(tag)}{": " + name if name else ""} - Windows 10 airgap paketi'


def self_test():
    repo = 'Owner-1/some-repo'
    src = ('[video.mp4](https://github.com/Owner-1/some-repo/releases/download/t/video.mp4) ve '
           '[kaynak](https://x.com/Someone/status/1).\n'
           'Adres: https://github.com/owner-1/some-repo/blob/main/CHANGELOG.md\n'
           '<https://raw.githubusercontent.com/Owner-1/some-repo/main/a.md>\n'
           'Depo: Owner-1/some-repo, upstream https://github.com/Owner-10/other\n')
    out = strip_account_links(src, repo)
    assert out == ('video.mp4 ve [kaynak](https://x.com/Someone/status/1).\nAdres: \n\n'
                   'Depo: some-repo, upstream https://github.com/Owner-10/other\n'), out
    assert release_title('v1.2.3', None) == 'Hermes v1.2.3 - Windows 10 airgap paketi'
    assert release_title('v1.2.3', '**Sürümün adı: The X Release.** Metin') == \
        'Hermes v1.2.3: The X Release - Windows 10 airgap paketi'
    assert version_heading('v1.2.3', '1 Ocak 2026', name='The X Release') == '### Hermes v1.2.3 (The X Release) — 1 Ocak 2026'
    assert version_heading('v1.2.3', '1 Ocak 2026', level=2) == '## Hermes v1.2.3 — 1 Ocak 2026'
    tags = ['v1.1.10', 'v1.1.2', 'v1.1.1-markitdown', 'v1.1.1', 'v1.0.8']
    assert sorted(tags, key=ver) == tags[::-1]
    assert ver('v1.1.1b1') is None and ver('v1.1.1-') is None
    assert version_heading('v1.1.1-markitdown', '1 Ocak 2026') == '### Hermes v1.1.1 + markitdown — 1 Ocak 2026'
    assert release_title('v1.1.1-markitdown', None) == 'Hermes v1.1.1 + markitdown - Windows 10 airgap paketi'
    log('self-test OK')
    return 0


def log(msg):
    print(f'[release_notes] {msg}', file=sys.stderr, flush=True)


def gh(path):
    req = urllib.request.Request('https://api.github.com/' + path.lstrip('/'),
                                 headers={'Accept': 'application/vnd.github+json', 'User-Agent': 'hermes-airgap-notes'})
    tok = os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')
    if tok:
        req.add_header('Authorization', f'Bearer {tok}')
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def ver(tag):
    """Sort key: (major, minor, patch, suffix); the plain package comes first."""
    m = STABLE.match(tag or '')
    return (*map(int, m.groups()[:3]), m[4] or '') if m else None


def upstream_tag(tag):
    return tag.split('-')[0]


def label(tag):
    """How a tag is written in the notes: v1.1.1-markitdown -> v1.1.1 + markitdown"""
    return tag.replace('-', ' + ')


def tr_date(iso):
    from datetime import datetime, timedelta, timezone
    if not iso:
        return ''
    t = datetime.strptime(iso[:19], '%Y-%m-%dT%H:%M:%S').replace(tzinfo=timezone.utc).astimezone(timezone(timedelta(hours=3)))
    return f'{t.day} {TR_MONTHS[t.month - 1]} {t.year}'


def today_tr():
    from datetime import datetime, timedelta, timezone
    t = datetime.now(timezone(timedelta(hours=3)))
    return f'{t.day} {TR_MONTHS[t.month - 1]} {t.year}'


def default_notes_dir():
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'release-notes')


def list_note_tags(ndir):
    tags = []
    if not os.path.isdir(ndir):
        return tags
    for name in os.listdir(ndir):
        if name.endswith('.md') and ver(name[:-3]):
            tags.append(name[:-3])
    return tags


def read_curated(tag, ndir):
    path = os.path.join(ndir, f'{tag}.md')
    if os.path.isfile(path):
        return open(path, encoding='utf-8').read().strip()
    return None


def airgap_release_dates(repo):
    dates = {}
    try:
        for page in range(1, 6):
            rows = gh(f'repos/{repo}/releases?per_page=100&page={page}')
            for r in rows:
                tn = r.get('tag_name') or ''
                if tn.startswith('hermes-') and ver(tn[len('hermes-'):]) and not r.get('draft'):
                    dates[tn[len('hermes-'):]] = tr_date(r.get('published_at') or '')
            if len(rows) < 100:
                break
    except Exception as e:  # noqa: BLE001
        log(f'airgap release dates lookup failed: {e}')
    return dates


def all_airgap_tags(ndir, dates):
    return sorted(set(list_note_tags(ndir)) | set(dates), key=ver)


def note_for_tag(tag, ndir, missing=None):
    text = read_curated(tag, ndir)
    if text:
        return text
    if missing is not None:
        missing.append(tag)
    return 'Bu sürüm için kayıtlı Türkçe not yok.'


def version_heading(tag, date, level=3, name=''):
    head = '#' * level + f' Hermes {label(tag)}' + (f' ({name})' if name else '')
    return f'{head} — {date}' if date else head


def render_previous_section(chunks, collapsed, dropped):
    parts = ['## Önceki sürümler', '']
    parts.extend(chunks)
    if collapsed:
        parts.append('<details>')
        parts.append('<summary>Daha eski sürümler</summary>')
        parts.append('')
        parts.extend(collapsed)
        parts.append('</details>')
        parts.append('')
    if dropped:
        parts.append('_Daha eski notlar `CHANGELOG.md` dosyasında yer almaktadır._')
        parts.append('')
    elif chunks or collapsed:
        parts.append('_Bütün geçmiş notlar `CHANGELOG.md` dosyasında yer almaktadır._')
        parts.append('')
    return '\n'.join(parts)


def previous_versions_section(tag, ndir, dates, current_len, pkg_len, missing=None):
    older = [t for t in reversed(all_airgap_tags(ndir, dates)) if ver(t) and ver(t) < ver(tag)]
    if not older:
        return ''
    items = []
    for t in older:
        block = version_heading(t, dates.get(t, ''), name=release_name(read_curated(t, ndir))) + '\n\n' + note_for_tag(t, ndir, missing) + '\n'
        items.append(block)

    def size_of(expanded, collapsed, dropped):
        return current_len + pkg_len + 80 + len(render_previous_section(expanded, collapsed, dropped))

    # All expanded first. <details> does not shrink the GitHub body, so the only way
    # to stay under the limit is to omit the oldest notes and point at CHANGELOG.md.
    if size_of(items, [], False) <= BODY_SOFT_LIMIT:
        return render_previous_section(items, [], False)

    kept = items[:]
    dropped = False
    while kept and size_of(kept, [], True) > BODY_SOFT_LIMIT:
        kept = kept[:-1]
        dropped = True
    expanded, folded = kept, []
    if len(kept) > KEEP_EXPANDED:
        expanded, folded = kept[:KEEP_EXPANDED], kept[KEEP_EXPANDED:]
    log(f'body near GitHub limit; kept={len(kept)} expanded={len(expanded)} folded={len(folded)} dropped={dropped}')
    return render_previous_section(expanded, folded, dropped)


def airgap_changelog_section(ndir, dates, missing=None):
    tags = list(reversed(all_airgap_tags(ndir, dates)))
    lines = [
        '## Airgap paketleri',
        '',
        'Bu bölüm `release-notes/` altındaki Türkçe sürüm notlarından üretilmektedir. En yeni sürüm üstte yer almaktadır. Başlıktaki tarih, bu repodaki airgap paketinin yayın tarihidir.',
        '',
    ]
    for t in tags:
        lines.append(version_heading(t, dates.get(t, ''), level=2, name=release_name(read_curated(t, ndir))))
        lines.append('')
        lines.append(note_for_tag(t, ndir, missing))
        lines.append('')
    return '\n'.join(lines).rstrip() + '\n'


def write_changelog(path, airgap_section):
    existing = open(path, encoding='utf-8').read() if os.path.isfile(path) else ''
    factory = ''
    if existing:
        m = re.search(re.escape(FACTORY_START) + r'(.*?)' + re.escape(FACTORY_END), existing, flags=re.S)
        if m:
            factory = m.group(1).strip()
        else:
            factory = re.sub(r'^#\s*CHANGELOG\s*', '', existing).strip()
            if factory and not re.match(r'##\s+Factory', factory):
                factory = '## Factory ve kurulum asistanı\n\n' + factory
    if not factory:
        factory = '## Factory ve kurulum asistanı'
    text = (
        '# Değişiklik günlüğü\n\n'
        f'{AIRGAP_START}\n{airgap_section.rstrip()}\n{AIRGAP_END}\n\n'
        f'{FACTORY_START}\n{factory.rstrip()}\n{FACTORY_END}\n'
    )
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    return text


def upstream_releases():
    out = []
    for page in range(1, 6):
        rows = gh(f'repos/{UP}/releases?per_page=100&page={page}')
        out += [r for r in rows if not r['draft'] and not r['prerelease'] and '-' not in r['tag_name'] and ver(r['tag_name'])]
        if len(rows) < 100:
            break
    return sorted(out, key=lambda r: ver(r['tag_name']))


def previous_tag(tag, ups, repo):
    """Base = newest airgap release of this repo older than tag; else previous upstream stable."""
    v = ver(tag)
    try:
        own = [r['tag_name'][len('hermes-'):] for r in gh(f'repos/{repo}/releases?per_page=100')
               if r['tag_name'].startswith('hermes-')]
        own = sorted((t for t in own if ver(t) and ver(t) < v), key=ver)
        if own:
            return own[-1], 'önceki airgap paketi'
    except Exception as e:  # noqa: BLE001
        log(f'own releases lookup failed: {e}')
    older = [r['tag_name'] for r in ups if ver(r['tag_name']) < v]
    return (older[-1] if older else None), 'önceki stabil upstream sürüm'


def commit_subjects(prev, tag, limit=400):
    subs, page = [], 1
    while page <= 5:
        d = gh(f'repos/{UP}/compare/{prev}...{tag}?per_page=100&page={page}')
        for c in d.get('commits', []):
            if len(c.get('parents', [])) == 1:
                subs.append(c['commit']['message'].split('\n', 1)[0])
        if len(d.get('commits', [])) < 100:
            break
        page += 1
    return subs[:limit]


SYSTEM = """Sen Hermes Agent sürüm notlarını Türkçeye aktaran titiz bir teknik yazarsın. Metni bir mühendis, iş arkadaşlarına e-postayla gönderecek.
Kurallar:
- Yalnızca sana verilen upstream sürüm notlarında ve commit başlıklarında AÇIKÇA yazanı anlat. Özellik, sayı, tarih, isim UYDURMA; emin olmadığın şeyi yazma.
- Dil: sade, sıcak, gündelik ama profesyonel Türkçe. Resmî/bürokratik tutanak dili kullanma. Her cümle tam bir fiille bitsin.
- Bilinen İngilizce teknik terimler (CLI, gateway, plugin, MCP, Desktop, commit, PR) İngilizce kalabilir. Komut ve dosya adlarını `kod` biçiminde yaz.
- Biçim (Markdown, başlık seviyesi ###):
  1. Tek paragraf "Kısaca": sürümün türü (yama/ana sürüm) ve kapsamı, notlarda geçen sayılarla.
  2. "### Öne çıkanlar": 4-8 madde. Her madde **kalın kısa başlık** + bunun kullanıcı için ne anlama geldiğini anlatan 1-2 cümle.
  3. "### Küçük düzeltmeler ve iyileştirmeler": konuya göre gruplanmış kısa maddeler (en fazla 10).
- Bağımlılık güvenlik güncellemelerini tek maddede topla. Test, CI, docs, refactor commit'lerini atla.
- İndirme, kurulum ve link bölümü EKLEME; o kısım ayrıca ekleniyor. Giriş başlığı da ekleme.
- Sadece Markdown metnini döndür."""


def llm_summary(tag, prev, notes_blob, subjects):
    key = os.environ.get('NOTES_LLM_API_KEY', '').strip()
    if not key:
        return None, 'NOTES_LLM_API_KEY tanımlı değil'
    base = (os.environ.get('NOTES_LLM_BASE_URL') or 'https://api.openai.com/v1').rstrip('/')
    model = os.environ.get('NOTES_LLM_MODEL') or 'gpt-4.1'
    user = (f'Hermes Agent {prev} → {tag} arasındaki değişiklikler.\n\n=== UPSTREAM SÜRÜM NOTLARI ===\n{notes_blob[:30000]}\n\n'
            f'=== COMMIT BAŞLIKLARI (merge hariç, {len(subjects)} adet) ===\n' + '\n'.join(subjects)[:30000])
    body = json.dumps({'model': model, 'temperature': 0.2,
                       'messages': [{'role': 'system', 'content': SYSTEM}, {'role': 'user', 'content': user}]}).encode()
    req = urllib.request.Request(f'{base}/chat/completions', data=body, method='POST',
                                 headers={'Content-Type': 'application/json', 'Authorization': f'Bearer {key}'})
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            text = json.load(r)['choices'][0]['message']['content'].strip()
    except Exception as e:  # noqa: BLE001
        return None, f'model çağrısı başarısız: {type(e).__name__}'
    text = re.sub(r'^```(?:markdown|md)?\s*\n|\n```\s*$', '', text).strip()
    if len(text) < 200 or 'Öne çıkanlar' not in text:
        return None, 'model çıktısı beklenen biçimde değil'
    return text + f'\n\n_Bu özet upstream notları ve commit listesinden yapay zekâ ile ({model}) hazırlandı._', 'ok'


def main():
    if sys.argv[1:] == ['--self-test']:
        return self_test()
    ap = argparse.ArgumentParser()
    ap.add_argument('--tag', required=True)
    ap.add_argument('--repo', default=os.environ.get('GITHUB_REPOSITORY', 'PashaBuilds/hermes-win10-airgap'))
    ap.add_argument('--package-notes', help='package/zip/install part of the body (markers block is stripped)')
    ap.add_argument('--out-summary', required=True)
    ap.add_argument('--out-body', required=True)
    ap.add_argument('--out-changelog', help='rewrite the airgap section of this CHANGELOG.md (factory history is kept)')
    ap.add_argument('--out-title', help='write the release title to this file')
    ap.add_argument('--notes-dir', help='directory of curated release-notes/<tag>.md files')
    ap.add_argument('--no-curated', action='store_true', help='ignore release-notes/<tag>.md (testing)')
    a = ap.parse_args()
    tag = a.tag.strip()
    zip_name = f'HermesAirgapBundle_{tag}_Win10_Desktop'
    up_url = f'https://github.com/{UP}/releases/tag/{upstream_tag(tag)}'
    ndir = a.notes_dir or default_notes_dir()
    missing = []

    prev, prev_kind, date, up_body, window = None, '', '', '', []
    dates = {}
    try:
        dates = airgap_release_dates(a.repo)
        ups = upstream_releases()
        cur = next((r for r in ups if r['tag_name'] == upstream_tag(tag)), None)
        if cur:
            date, up_body = tr_date(cur.get('published_at') or ''), (cur.get('body') or '').strip()
        prev, prev_kind = previous_tag(tag, ups, a.repo)
        if prev:  # every upstream stable release in (prev, tag], newest first
            window = [r for r in reversed(ups) if ver(prev) < ver(r['tag_name']) <= ver(tag)]
    except Exception as e:  # noqa: BLE001
        log(f'upstream lookup failed: {e}')

    if tag not in dates:
        dates[tag] = today_tr()

    span = f'{label(prev)} → {label(tag)}' if prev else label(tag)
    name = release_name(read_curated(tag, ndir))
    head = f'## Hermes Agent {span}{" (" + name + ")" if name else ""}: bu sürümde neler var?\n\n'
    meta = [f'Upstream yayın tarihi: {date}' if date else None,
            f'karşılaştırma: {prev_kind} {label(prev)}' if prev else None]
    meta = ' · '.join(m for m in meta if m)
    if meta:
        head += f'_{meta}_\n\n'

    summary, source = None, ''
    curated = os.path.join(ndir, f'{tag}.md')
    if not a.no_curated and os.path.isfile(curated):
        summary, source = open(curated, encoding='utf-8').read().strip(), 'curated'
    if summary is None and prev:
        try:
            blob = '\n\n'.join(f"# {r['tag_name']}\n{(r.get('body') or '').strip()}" for r in window) or up_body
            summary, why = llm_summary(tag, prev, blob, commit_subjects(upstream_tag(prev), upstream_tag(tag)))
            source = 'llm' if summary else why
        except Exception as e:  # noqa: BLE001
            source = f'özet girdisi alınamadı: {type(e).__name__}'
    if summary is None:
        log(f'fallback: {source}')
        summary = ('> **Not:** Bu sürüm için Türkçe özet otomatik olarak üretilemedi'
                   + (f' ({source})' if source else '') + '. Aşağıda upstream\'in kendi (İngilizce) sürüm notları yer alıyor; '
                   'Türkçe özet daha sonra eklenebilir.\n\n')
        notes = '\n\n'.join(f"#### {r['tag_name']}\n\n" + re.sub(r'^# Hermes Agent v[^\n]*\n', '', (r.get('body') or '').strip())
                              for r in window) or up_body \
            or f'Upstream notlarına ulaşılamadı: {up_url}'
        notes = re.sub(r'^(#{1,3}) ', '#### ', notes, flags=re.M).replace('<!-- HERMES_BUILDS_TABLE -->', '').strip()
        summary += '<details><summary>Upstream sürüm notları (İngilizce)</summary>\n\n' + notes + '\n\n</details>'
        source = 'fallback'

    foot = ('\n\n### İndirme ve kurulum\n\n'
            f'- **Paket:** `{zip_name}.zip` (Windows 10 x64, internetsiz kurulum).\n'
            '- **Bütünlük:** Zip\'in yanındaki `.sha256` dosyasıyla aktarımdan sonra SHA256 değerini kontrol edebilirsiniz.\n'
            '- **Kurulum:** `HermesKurulumAsistani.exe` dosyasını zip\'in yanına koyup çalıştırın. Asistan aynı klasördeki zip\'i '
            'kendiliğinden seçmekte, kurulu sürümü ve paket sürümünü yan yana göstermekte ve kurulumu ekrandan yürütmektedir. Önceki sürüm '
            've ayarlar kurulum sırasında yedeklenmektedir. Sorun olursa asistanın özet sayfasındaki "Son güncellemeyi geri al" düğmesiyle son kurulumu geri alabilirsiniz.\n')
    current = head + summary + foot

    pkg = ''
    if a.package_notes and os.path.isfile(a.package_notes):
        pkg = open(a.package_notes, encoding='utf-8').read()
        pkg = re.sub(re.escape(START) + r'.*?' + re.escape(END), '', pkg, flags=re.S)
        pkg = re.sub(r'^\s*(---\s*)?(## Paket bilgileri\s*)?', '', pkg).strip()
        # Either the .bat block of a fresh build or the wizard text an earlier run put there.
        pkg = re.sub(r'\*\*Kurulum \(intranet\)\*\*\s*\n(```bat\n.*?\n```|`HermesKurulumAsistani\.exe`[^\n]*)', lambda _: INSTALL_PKG, pkg, flags=re.S)
        pkg = pkg.replace(SIGNATURE_OLD, SIGNATURE_PKG)

    prev_md = previous_versions_section(tag, ndir, dates, len(current), len(pkg) + 40, missing)
    full = strip_account_links(current + (('\n\n' + prev_md) if prev_md else ''), a.repo)
    pkg = strip_account_links(pkg, a.repo)
    with open(a.out_summary, 'w', encoding='utf-8', newline='\n') as f:
        f.write(full + '\n')

    body = f'{START}\n{full}\n{END}\n\n---\n\n## Paket bilgileri\n\n{pkg}\n'
    with open(a.out_body, 'w', encoding='utf-8', newline='\n') as f:
        f.write(body)

    if a.out_title:
        with open(a.out_title, 'w', encoding='utf-8', newline='\n') as f:
            f.write(release_title(tag, read_curated(tag, ndir)) + '\n')

    if a.out_changelog:
        # Repo CHANGELOG lists every known airgap version, not only those older than --tag.
        cl_missing = []
        section = strip_account_links(airgap_changelog_section(ndir, dates, cl_missing), a.repo)
        write_changelog(a.out_changelog, section)
        if cl_missing:
            log('changelog tags without curated notes: ' + ', '.join(cl_missing))

    if missing:
        log('previous versions without curated notes: ' + ', '.join(missing))
    log(f'tag={tag} prev={prev} source={source} summary={len(full)} chars body={len(body)} chars')
    if os.environ.get('GITHUB_OUTPUT'):
        with open(os.environ['GITHUB_OUTPUT'], 'a', encoding='utf-8') as f:
            f.write(f'source={source}\nprev={prev or ""}\nmissing={",".join(missing)}\n')
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except Exception as e:  # noqa: BLE001  last resort: never block the release
        log(f'unexpected error: {e!r}')
        sys.exit(0)
