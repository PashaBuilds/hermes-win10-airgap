#!/usr/bin/env python3
"""Build the offline GitLab handoff folder (gitlab-paketi/).

The folder is meant to be the first (and later) commit of a company GitLab
project that stays air-gapped. It contains only local text: a Kurulum Asistanı
centred README, a link-free CHANGELOG, curated release notes, a short
paste-ready release description for this version only, SHA256SUMS and a
.gitignore. Zip and exe stay out of git; they belong on the GitLab Releases
page.

Reuses tag listing and note loading from release_notes.py. SHA256 values are
never invented: they come from explicit arguments, sidecar files, or published
release asset digests.

The output is rejected if any file matches: https?:// | www. | github | .com | .io
"""
from __future__ import annotations

import argparse
import os
import re
import sys
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import release_notes as rn  # noqa: E402

FORBIDDEN = re.compile(r'https?://|www\.|github|\.com\b|\.io\b', re.I)
INSTALLER_TAG = re.compile(r'^kurulum-asistani-v(\d+)\.(\d+)\.(\d+)$')
SHA256_RE = re.compile(r'\b([0-9a-fA-F]{64})\b')

DEFAULT_EXE_NAME = 'HermesKurulumAsistani.exe'
GITIGNORE = """\
*.zip
*.exe
*.7z
*.msi
Thumbs.db
Desktop.ini
.DS_Store
*.tmp
*.swp
*~
"""


def log(msg: str) -> None:
    print(f'[gitlab_paketi] {msg}', file=sys.stderr, flush=True)


def repo_root_from_here() -> str:
    return os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))


def template_path() -> str:
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gitlab_paketi_readme.md.tpl')


def zip_name_for(tag: str) -> str:
    return f'HermesAirgapBundle_{tag}_Win10_Desktop.zip'


def notes_name_for(tag: str) -> str:
    return f'SURUM-NOTLARI-{tag}.md'


def release_tag_for(tag: str) -> str:
    return f'hermes-{tag}'


def render(template: str, mapping: dict) -> str:
    out = template
    for key, value in mapping.items():
        out = out.replace('{{' + key + '}}', str(value))
    leftover = re.findall(r'\{\{[A-Z0-9_]+\}\}', out)
    if leftover:
        raise SystemExit(f'unreplaced template placeholders: {", ".join(leftover)}')
    return out


def strip_online_refs(text: str) -> str:
    """Remove URLs and online host references; keep surrounding prose."""
    text = re.sub(r'\[([^\]]*)\]\(\s*https?://[^)]+\)', r'\1', text, flags=re.I)
    text = re.sub(r'<https?://[^>]+>', '', text, flags=re.I)
    text = re.sub(r'https?://[^\s)\]>`"\']+', '', text, flags=re.I)
    text = re.sub(r'\bwww\.[^\s)\]>`"\']+', '', text, flags=re.I)

    replacements = [
        (r'Bu paket GitHub sürümü', 'Bu paket resmî sürüm'),
        (r'Bu etiket GitHub sürümü', 'Bu etiket resmî sürüm'),
        (r"GitHub'u beklerken", 'güncelleme kaynağını beklerken'),
        (r'GitHub CLI', 'resmî komut satırı aracı'),
        (r'GitHub Models', 'model hizmeti'),
        (r'GITHUB_TOKEN', 'erişim jetonu'),
        (r'\(GitHub `releases/latest`\)', '(en son kararlı sürüm)'),
        (r'`?\.github/scripts/release_notes\.py`?', 'sürüm notu betiği'),
        (r'`?\.github/scripts/`?', 'betikler/'),
        (r'`?\.github/workflows/([^`\s]+)`?', r'iş akışı \1'),
        (r'\.github/', ''),
        (r'\bGitHub\b', 'kaynak deposu'),
        (r'\bgithub\b', 'kaynak deposu'),
    ]
    for pat, repl in replacements:
        text = re.sub(pat, repl, text)

    text = re.sub(
        r'(İndirme sayfası|İndirme)[ \t]*:[ \t]*',
        'Paket bu projenin Releases sayfasındadır. ',
        text,
    )
    text = re.sub(
        r'Kaynak:[ \t]*(—[ \t]*)?(yanında `docs/video/KAYNAK\.txt`\.)?',
        'Kaynak bilgisi paket içindeki `docs/video/KAYNAK.txt` dosyasındadır.',
        text,
    )
    text = re.sub(r'^- Upstream:[ \t]*$', '', text, flags=re.M)
    text = re.sub(r'^- Karşılaştırma:[ \t]*$', '', text, flags=re.M)
    text = re.sub(r'[ \t]+\n', '\n', text)
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip() + '\n'


def assert_offline(root: str) -> None:
    hits = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in {'.git'}]
        for name in filenames:
            path = os.path.join(dirpath, name)
            try:
                text = open(path, encoding='utf-8').read()
            except UnicodeDecodeError:
                continue
            for i, line in enumerate(text.splitlines(), 1):
                if FORBIDDEN.search(line):
                    rel = os.path.relpath(path, root)
                    hits.append(f'{rel}:{i}:{line}')
    if hits:
        log('offline check failed; forbidden online references:')
        for h in hits:
            log('  ' + h)
        raise SystemExit(1)
    log(f'offline check clean: {root}')


def parse_sha(value: str) -> str:
    m = SHA256_RE.search(value or '')
    if not m:
        raise SystemExit(f'could not parse SHA256 from: {value!r}')
    return m.group(1).lower()


def sha_from_file(path: str) -> str:
    return parse_sha(open(path, encoding='utf-8').read())


def digest_from_asset(asset: dict) -> str | None:
    digest = (asset or {}).get('digest') or ''
    if digest.lower().startswith('sha256:'):
        return parse_sha(digest.split(':', 1)[1])
    return None


def gh_releases(repo: str):
    rows = []
    try:
        for page in range(1, 6):
            chunk = rn.gh(f'repos/{repo}/releases?per_page=100&page={page}')
            rows.extend(chunk)
            if len(chunk) < 100:
                break
    except Exception as e:  # noqa: BLE001
        log(f'release lookup failed: {e}')
    return rows


def lookup_zip_asset(repo: str, tag: str):
    rtag = release_tag_for(tag)
    want = zip_name_for(tag)
    try:
        rel = rn.gh(f'repos/{repo}/releases/tags/{rtag}')
    except Exception as e:  # noqa: BLE001
        log(f'airgap release {rtag} lookup failed: {e}')
        return None, None
    for asset in rel.get('assets') or []:
        if asset.get('name') == want:
            sha = digest_from_asset(asset)
            return want, sha
    return want, None


def published_notes_tag(ndir: str, repo: str) -> str:
    """Newest curated notes tag whose airgap zip is already published.

    A notes file for a version that is not released yet must not make the
    handoff check demand that zip's SHA256. The release workflow passes an
    explicit tag once the zip exists.
    """
    tags = sorted(rn.list_note_tags(ndir), key=lambda t: rn.ver(t) or ())
    chosen = None
    for tag in tags:
        _name, sha = lookup_zip_asset(repo, tag)
        if sha:
            chosen = tag
            log(f'published airgap zip for {tag}')
    if chosen:
        return chosen
    if tags:
        log(f'no published airgap zip; falling back to newest notes tag {tags[-1]}')
        return tags[-1]
    raise SystemExit('no release-notes/vX.Y.Z.md files')


def lookup_latest_installer(repo: str):
    """Highest kurulum-asistani-vX.Y.Z release, including pre-releases.

    The assistant ships as a pre-release. Skipping those would keep an older
    stable tag (for example v1.0.2) after v1.0.4 is published.
    """
    best = None
    best_ver = None
    for rel in gh_releases(repo):
        tn = rel.get('tag_name') or ''
        m = INSTALLER_TAG.match(tn)
        if not m or rel.get('draft'):
            continue
        ver = tuple(int(x) for x in m.groups())
        if best_ver is None or ver > best_ver:
            best, best_ver = rel, ver
    if not best:
        return None, None, None
    inst_ver = '.'.join(str(x) for x in best_ver)
    for asset in best.get('assets') or []:
        if asset.get('name') == DEFAULT_EXE_NAME:
            sha = digest_from_asset(asset)
            return DEFAULT_EXE_NAME, sha, inst_ver
    return DEFAULT_EXE_NAME, None, inst_ver


def dates_from_changelog(changelog: str) -> dict:
    dates = {}
    for m in re.finditer(r'^## Hermes (v\d+\.\d+\.\d+(?: \+ \w+)?)(?: \([^)\n]*\))? — ([^\n]+)\s*$', changelog, re.M):
        dates[m.group(1).replace(' + ', '-')] = m.group(2).strip()
    return dates


MAX_HIGHLIGHT_BULLETS = 8
MAX_BULLET_CHARS = 280
HIGHLIGHT_HEADING = re.compile(r'öne çıkanlar', re.I)
SKIP_SECTION = re.compile(r'indirme|kurulum|dosyalar ve|bütünlük|sha256', re.I)
HEADING_LINE = re.compile(r'^(#{1,6})\s+(.+?)\s*$')
BOLD_LEAD = re.compile(r'^(-\s+\*\*[^*]+\*\*)\s*(.*)$')


def _heading_title(line: str) -> str | None:
    m = HEADING_LINE.match(line)
    return m.group(2).strip() if m else None


def _bullets_from(body: str) -> list[str]:
    bullets: list[str] = []
    current: list[str] = []
    for line in body.splitlines():
        if line.startswith('- '):
            if current:
                bullets.append('\n'.join(current).strip())
            current = [line]
        elif current and (line.startswith('  ') or line.startswith('\t')):
            current.append(line)
        elif current:
            bullets.append('\n'.join(current).strip())
            current = []
    if current:
        bullets.append('\n'.join(current).strip())
    return [b for b in bullets if b]


SENTENCE_END = re.compile(r'[.!?](?=\s|$)')


def _whole_sentences(text: str, limit: int) -> str:
    """Longest prefix of whole sentences that fits in limit characters.

    A full stop inside parentheses, e.g. "(ör. LibreOffice yoksa)", is not a
    sentence end, so the cut never leaves an unclosed parenthesis.
    """
    best = ''
    for m in SENTENCE_END.finditer(text):
        end = m.end()
        if end > limit:
            break
        prefix = text[:end]
        if prefix.count('(') != prefix.count(')'):
            continue
        best = prefix
    return best.strip()


def trim_bullet(bullet: str) -> str:
    """Collapse wrapping and keep a short, deterministic form of one list item.

    A long "- **Başlık.** Açıklama" item keeps its title and as many whole
    sentences of the explanation as fit; it never ends in a bare "**.".
    """
    text = re.sub(r'\s+', ' ', bullet).strip()
    if len(text) <= MAX_BULLET_CHARS:
        return text
    m = BOLD_LEAD.match(text)
    if m:
        title = m.group(1).rstrip()
        rest = m.group(2).strip()
        if not re.search(r'[.!?:]\*\*$', title):
            title = title[:-2].rstrip() + '.**'
        room = MAX_BULLET_CHARS - len(title) - 1
        lead = _whole_sentences(rest, room) if room > 0 else ''
        return f'{title} {lead}' if lead else title
    # First sentence, otherwise a hard cap at a word boundary.
    cut = re.match(r'^(.{1,' + str(MAX_BULLET_CHARS) + r'}?[.!?])(\s|$)', text)
    if cut:
        return cut.group(1).strip()
    trimmed = text[:MAX_BULLET_CHARS].rsplit(' ', 1)[0].rstrip('.,;:') + '.'
    return trimmed


def highlights_from_note(text: str) -> list[str]:
    """Take top bullets from Öne çıkanlar, else the first non-install section.

    Capped and trimmed so the GitLab release description stays short and the
    gitlab-paketi CI diff stays deterministic.
    """
    sections: list[tuple[str, list[str]]] = [('', [])]
    for line in (text or '').splitlines():
        title = _heading_title(line)
        if title is not None:
            sections.append((title, []))
        else:
            sections[-1][1].append(line)

    def take(body_lines: list[str]) -> list[str]:
        bullets = _bullets_from('\n'.join(body_lines))
        return [trim_bullet(b) for b in bullets[:MAX_HIGHLIGHT_BULLETS]]

    for title, lines in sections:
        if title and HIGHLIGHT_HEADING.search(title):
            found = take(lines)
            if found:
                return found
    for title, lines in sections:
        if title and SKIP_SECTION.search(title):
            continue
        found = take(lines)
        if found:
            return found
    return []


def installer_version_from_csproj(root: str) -> str | None:
    path = os.path.join(root, 'installer-app', 'src', 'HermesKurulumAsistani.csproj')
    if not os.path.isfile(path):
        return None
    text = open(path, encoding='utf-8').read()
    m = re.search(r'<Version>([^<]+)</Version>', text)
    return m.group(1).strip() if m else None


def write_text(path: str, text: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if not text.endswith('\n'):
        text += '\n'
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


def sha256sums_text(entries: list[tuple[str, str]]) -> str:
    lines = [f'{sha}  {name}' for sha, name in entries]
    return '\n'.join(lines) + '\n'


def build_release_description(tag: str, highlights: list[str],
                              zip_name: str, zip_sha: str, exe_name: str, exe_sha: str,
                              name: str = '') -> str:
    if not highlights:
        raise SystemExit(f'no highlights could be derived from release-notes/{tag}.md')
    parts = [f'# Hermes Agent {rn.label(tag)}{": " + name if name else ""}', '']
    parts.append('## Bu sürümde öne çıkanlar')
    parts.append('')
    parts.extend(highlights)
    parts.append('')
    parts.append('## Kurulum')
    parts.append('')
    parts.append(
        'Kurulum **Hermes Kurulum Asistanı** ile yapılmaktadır. '
        f'`{exe_name}` dosyasını `{zip_name}` dosyasının yanına koyun ve çalıştırın. '
        'Asistan aynı klasördeki zip paketini kendiliğinden seçmektedir.'
    )
    parts.append('')
    parts.append(
        'Asistan sırasıyla paketi kontrol etmekte, şirket sertifikasını işlemekte, kurulumu çalıştırmakta '
        've isteğe bağlı model bağlantısını sormaktadır. Ayrıntılı adımlar `README.md` dosyasında yer almaktadır.'
    )
    parts.append('')
    parts.append('## Dosyalar ve SHA256')
    parts.append('')
    parts.append('Bu sürümün Releases sayfasına eklenecek dosyalar aşağıda verilmiştir.')
    parts.append('')
    parts.append('| Dosya | SHA256 |')
    parts.append('|---|---|')
    parts.append(f'| `{zip_name}` | `{zip_sha}` |')
    parts.append(f'| `{exe_name}` | `{exe_sha}` |')
    parts.append('')
    parts.append('İndirdiğiniz dosyayı PowerShell\'de şu komutlarla doğrulayabilirsiniz.')
    parts.append('')
    parts.append('```powershell')
    parts.append(f'Get-FileHash .\\{zip_name} -Algorithm SHA256')
    parts.append(f'Get-FileHash .\\{exe_name} -Algorithm SHA256')
    parts.append('```')
    parts.append('')
    parts.append(
        'Önceki sürümler ve tüm değişiklikler için `CHANGELOG.md` dosyasına ve `release-notes/` klasörüne bakabilirsiniz.'
    )
    return '\n'.join(parts).rstrip() + '\n'


def zip_folder(src_dir: str, zip_path: str, inner_root: str) -> None:
    os.makedirs(os.path.dirname(os.path.abspath(zip_path)) or '.', exist_ok=True)
    with zipfile.ZipFile(zip_path, 'w', compression=zipfile.ZIP_DEFLATED) as zf:
        for dirpath, dirnames, filenames in os.walk(src_dir):
            dirnames.sort()
            for name in sorted(filenames):
                full = os.path.join(dirpath, name)
                rel = os.path.relpath(full, src_dir)
                arc = os.path.join(inner_root, rel).replace('\\', '/')
                zf.write(full, arcname=arc)
    log(f'wrote zip {zip_path}')


def clear_output(out_dir: str) -> None:
    if not os.path.isdir(out_dir):
        return
    for dirpath, dirnames, filenames in os.walk(out_dir, topdown=False):
        for name in filenames:
            os.remove(os.path.join(dirpath, name))
        for name in dirnames:
            try:
                os.rmdir(os.path.join(dirpath, name))
            except OSError:
                pass


def build(a: argparse.Namespace) -> int:
    root = os.path.abspath(a.repo_root or repo_root_from_here())
    tag = (a.tag or '').strip()
    repo = a.repo or os.environ.get('GITHUB_REPOSITORY') or 'PashaBuilds/hermes-win10-airgap'
    ndir = a.notes_dir or rn.default_notes_dir()
    ndir = os.path.abspath(ndir)
    if tag == 'auto':
        tag = published_notes_tag(ndir, repo)
        log(f'auto tag -> {tag}')
    if not rn.ver(tag):
        raise SystemExit(f'Stable tag expected (vX.Y.Z), got {tag!r}')
    out_dir = os.path.abspath(a.out)
    changelog_src = a.changelog or os.path.join(root, 'CHANGELOG.md')

    zip_name = a.zip_name or zip_name_for(tag)
    exe_name = a.exe_name or DEFAULT_EXE_NAME
    zip_sha = parse_sha(a.zip_sha) if a.zip_sha else None
    exe_sha = parse_sha(a.exe_sha) if a.exe_sha else None
    inst_ver = a.installer_version
    if a.zip_sha_file:
        zip_sha = sha_from_file(a.zip_sha_file)
    if a.exe_sha_file:
        exe_sha = sha_from_file(a.exe_sha_file)

    if zip_sha is None:
        _name, looked = lookup_zip_asset(repo, tag)
        if looked:
            zip_sha = looked
            log(f'zip SHA256 from release {release_tag_for(tag)}: {zip_sha}')
    if exe_sha is None or not inst_ver:
        _ename, looked, looked_ver = lookup_latest_installer(repo)
        if looked and exe_sha is None:
            exe_sha = looked
            log(f'exe SHA256 from latest kurulum-asistani release: {exe_sha}')
        if looked_ver and not inst_ver:
            inst_ver = looked_ver
    if not inst_ver:
        inst_ver = installer_version_from_csproj(root)
    if not zip_sha:
        raise SystemExit(f'missing SHA256 for {zip_name}; pass --zip-sha or --zip-sha-file')
    if not exe_sha:
        raise SystemExit(f'missing SHA256 for {exe_name}; pass --exe-sha or --exe-sha-file')
    if not inst_ver:
        raise SystemExit('missing installer version; pass --installer-version')

    current_raw = rn.read_curated(tag, ndir)
    if not current_raw:
        raise SystemExit(f'no curated notes at {ndir}/{tag}.md')
    current = strip_online_refs(current_raw)
    highlights = highlights_from_note(current)

    changelog = open(changelog_src, encoding='utf-8').read()
    dates = rn.airgap_release_dates(repo)
    dates.update(dates_from_changelog(changelog))
    # Local changelog dates win for already-published packages if lookup is empty.

    tpl = open(template_path(), encoding='utf-8').read()
    readme = render(tpl, {
        'TAG': rn.label(tag),
        'FILE_TAG': tag,
        'ZIP_NAME': zip_name,
        'ZIP_SHA256': zip_sha,
        'EXE_NAME': exe_name,
        'EXE_SHA256': exe_sha,
        'INSTALLER_VERSION': inst_ver,
        'NOTES_NAME': notes_name_for(tag),
        'RELEASE_TAG': release_tag_for(tag),
    })

    clear_output(out_dir)
    write_text(os.path.join(out_dir, 'README.md'), strip_online_refs(readme))
    write_text(os.path.join(out_dir, 'CHANGELOG.md'), strip_online_refs(changelog))
    write_text(os.path.join(out_dir, '.gitignore'), GITIGNORE)
    write_text(os.path.join(out_dir, 'SHA256SUMS.txt'), sha256sums_text([(zip_sha, zip_name), (exe_sha, exe_name)]))
    write_text(
        os.path.join(out_dir, f'RELEASE-ACIKLAMASI-{tag}.md'),
        strip_online_refs(build_release_description(
            tag, highlights, zip_name, zip_sha, exe_name, exe_sha, rn.release_name(current)
        )),
    )

    # Only versioned note files; skip release-notes/README.md (it documents online tooling).
    for t in rn.list_note_tags(ndir):
        body = rn.read_curated(t, ndir) or ''
        write_text(os.path.join(out_dir, 'release-notes', f'{t}.md'), strip_online_refs(body))

    assert_offline(out_dir)

    if a.out_zip:
        zip_folder(out_dir, os.path.abspath(a.out_zip), a.zip_root)

    log(f'wrote {out_dir} for {tag} (installer v{inst_ver})')
    return 0


def self_test() -> int:
    sample = (
        'Bu paket GitHub sürümü (CLI) için yayımlandı.\n'
        '- **Paket:** `paket.zip` (internetsiz kurulum). İndirme: https://github.com/PashaBuilds/hermes-win10-airgap/releases/tag/hermes-v0.23.0\n'
        '- **Bütünlük:** SHA256 değerini kontrol edebilirsiniz.\n'
        'Kaynak: https://x.com/NousResearch/status/1 — yanında `docs/video/KAYNAK.txt`.\n'
        'Başlangıçtaki güncelleme denetimi GitHub\'u beklerken CLI\'dan çıkınca durur.\n'
        'Ayrıntı: `.github/scripts/release_notes.py`.\n'
        '[CHANGELOG.md](https://github.com/PashaBuilds/hermes-win10-airgap/blob/main/CHANGELOG.md).\n'
        'Sürüm seçimi (GitHub `releases/latest`).\n'
    )
    cleaned = strip_online_refs(sample)
    if FORBIDDEN.search(cleaned):
        print(cleaned)
        raise SystemExit('self-test: stripped text still has a forbidden reference')
    if 'CHANGELOG.md' not in cleaned:
        raise SystemExit('self-test: markdown link label was lost')
    if 'KAYNAK.txt' not in cleaned:
        raise SystemExit('self-test: local source path was lost')
    if cleaned.count('KAYNAK.txt') != 1:
        raise SystemExit('self-test: KAYNAK.txt mentioned more than once')
    if not any(line.startswith('- **Bütünlük:**') for line in cleaned.splitlines()):
        raise SystemExit('self-test: list item newline was eaten:\n' + cleaned)
    sample_notes = (
        '**Kısaca:** uzun bir giriş paragrafı burada durur ve açıklamaya girmemelidir.\n'
        '\n'
        '### Öne çıkanlar\n'
        '\n'
        '- **Birinci madde geldi.** Bu cümle kısa maddede kalır.\n'
        '- **İkinci madde değişti.** ' + ('uzatma ' * 40) + 'bitmedi.\n'
        '- **Üçüncü madde düzeldi.** Kisa kalir.\n'
        '- **Dördüncü madde sadeleşti.**\n'
        '- **Beşinci madde hızlandı.**\n'
        '- **Altıncı madde küçüldü.**\n'
        '- **Yedinci madde taşındı.**\n'
        '- **Sekizinci madde eklendi.**\n'
        '- **Dokuzuncu madde kapıdan içeri alınmaz.** Bu madde tavanı aştığı için düşer.\n'
        '\n'
        '### Küçük düzeltmeler ve iyileştirmeler\n'
        '\n'
        '- **Bu bölüm alınmaz.** Yalnızca öne çıkanlar kullanılır.\n'
        '\n'
        '### İndirme ve kurulum\n'
        '\n'
        '- **Paket:** bu bölüm yedek listede de atlanır.\n'
    )
    got = highlights_from_note(sample_notes)
    if len(got) != 8:
        raise SystemExit(f'self-test: expected 8 highlights, got {len(got)}: {got}')
    if 'Dokuzuncu' in '\n'.join(got) or 'alınmaz' in '\n'.join(got):
        raise SystemExit('self-test: cap or section filter failed: ' + repr(got))
    if 'uzatma' in got[1]:
        raise SystemExit('self-test: long bullet was not trimmed: ' + got[1])
    if not got[1].startswith('- **İkinci madde değişti.**'):
        raise SystemExit('self-test: trimmed bullet lost its title: ' + got[1])
    if 'Bu cümle kısa maddede kalır.' not in got[0]:
        raise SystemExit('self-test: short bullet was over-trimmed: ' + got[0])
    for b in got:
        if b.endswith('**.'):
            raise SystemExit('self-test: bullet ends in a bare "**.": ' + b)

    long_bullet = (
        '- **Export menüsü.** Önizleme Markdown, Word ve PDF olarak dışa aktarılabilir. '
        'Yazamadığı biçim gri görünür (ör. LibreOffice yoksa). '
        + ('Bu cümle tavanı aşar ve düşer ' * 12).strip() + '.'
    )
    lb = trim_bullet(long_bullet)
    if not lb.startswith('- **Export menüsü.** Önizleme Markdown'):
        raise SystemExit('self-test: long bullet lost its explanation: ' + lb)
    if not lb.endswith('(ör. LibreOffice yoksa).') or 'tavanı' in lb or len(lb) > MAX_BULLET_CHARS:
        raise SystemExit('self-test: long bullet cut at the wrong place: ' + lb)
    no_dot = trim_bullet('- **Başlıkta nokta yok** ' + ('uzun ' * 70).strip())
    if no_dot != '- **Başlıkta nokta yok.**':
        raise SystemExit('self-test: title-only bullet malformed: ' + no_dot)

    fallback_notes = (
        '### İndirme ve kurulum\n'
        '\n'
        '- **Paket:** atlanmalı.\n'
        '\n'
        '### Diğer değişiklikler\n'
        '\n'
        '- **Yedek maddesi kaldı.** Bu bölüm öne çıkanlar yokken kullanılır.\n'
    )
    fb = highlights_from_note(fallback_notes)
    if fb != ['- **Yedek maddesi kaldı.** Bu bölüm öne çıkanlar yokken kullanılır.']:
        raise SystemExit('self-test: fallback highlights failed: ' + repr(fb))

    log('self-test passed')
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description='Build the offline GitLab handoff folder.')
    p.add_argument('--tag', help='Hermes version tag, e.g. v0.23.6')
    p.add_argument('--repo-root', default=None)
    p.add_argument('--repo', default=None, help='owner/name used only to look up published SHA256 values')
    p.add_argument('--notes-dir', default=None)
    p.add_argument('--changelog', default=None)
    p.add_argument('--out', default='gitlab-paketi')
    p.add_argument('--out-zip', default=None, help='optional zip of the folder (hermes/ prefix by default)')
    p.add_argument('--zip-root', default='hermes', help='top-level directory name inside --out-zip')
    p.add_argument('--zip-name', default=None)
    p.add_argument('--zip-sha', default=None)
    p.add_argument('--zip-sha-file', default=None)
    p.add_argument('--exe-name', default=None)
    p.add_argument('--exe-sha', default=None)
    p.add_argument('--exe-sha-file', default=None)
    p.add_argument('--installer-version', default=None)
    p.add_argument('--self-test', action='store_true')
    a = p.parse_args()
    if a.self_test:
        return self_test()
    if not a.tag:
        p.error('--tag is required')
    return build(a)


if __name__ == '__main__':
    sys.exit(main())
