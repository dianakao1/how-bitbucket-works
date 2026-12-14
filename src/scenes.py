from lib import *

REM = (80, 190, 900, 670); LOC = (1020, 190, 1840, 670)
TERM = (80, 700, 1180, 1020); NOTE = (1220, 700, 1840, 1020)
GY = 470
RX = [170 + 130 * i for i in range(6)]
LX = [1110 + 130 * i for i in range(6)]
HASH = dict(A='e3a1b02', B='51c7d9e', C='9b1c3a0', D='4c2e9d1', E='7a8f0e2', F='81d4c3e', G='5be92a7', M='c41d9e0')

def packet(c, p0, p1, u, label, col, arc=130):
    if u <= 0 or u >= 1: return
    pc = ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - arc)
    x, y = qpt(p0, pc, p1, ease(u)); chip(c, x, y, label, col, 1, BG, DARK, 18)

def chain(c, xs, y, cols, alphas, bg=PANEL, labels=None):
    for i in range(1, len(xs)):
        a = min(alphas[i - 1], alphas[i])
        if a > 0: edge(c, xs[i - 1], y, xs[i], y, mix(bg, cols[i], a * 0.8), 5)
    for i, x in enumerate(xs):
        node(c, x, y, cols[i], alphas[i], bg, label=labels[i] if labels else None)

def move_x(t, xs, times, dur=0.45):
    x = xs[0]
    for i in range(1, len(xs)): x = lerp(x, xs[i], ease(prog(t, times[i], times[i] + dur)))
    return x

# ------------------------------------------------------------------ 0 title
def s_title(t):
    c = Cv(); y = 820; xs = [300 + 190 * i for i in range(8)]
    tim = [0.3 + i * 0.32 for i in range(8)]
    for i in range(1, 8): edge(c, xs[i - 1], y, xs[i], y, mix(BG, BLUE, 0.55), 5, prog(t, tim[i] - 0.3, tim[i]))
    by = 700; b1, b2 = (xs[3], by), (xs[4], by)
    edge(c, xs[2], y, b1[0], by, mix(BG, PURPLE, 0.6), 5, prog(t, 1.0, 1.4))
    edge(c, b1[0], by, b2[0], by, mix(BG, PURPLE, 0.6), 5, prog(t, 1.5, 1.8))
    edge(c, b2[0], by, xs[5], y, mix(BG, PURPLE, 0.6), 5, prog(t, 2.0, 2.3))
    for i in range(8): node(c, xs[i], y, BLUE, eo(prog(t, tim[i], tim[i] + 0.3)) * 0.8, BG)
    node(c, b1[0], by, PURPLE, eo(prog(t, 1.4, 1.7)) * 0.8, BG); node(c, b2[0], by, PURPLE, eo(prog(t, 1.8, 2.1)) * 0.8, BG)
    a = eo(prog(t, 0.5, 1.3)); dy = (1 - a) * 30
    text(c, 960, 330 + dy, 'How Bitbucket Works', F('xb', 124), mix(BG, TEXT, a), 'mm')
    a2 = eo(prog(t, 1.0, 1.8))
    text(c, 960, 440 + dy, 'Git + Bitbucket, animated — every command you need to start', F('r', 38), mix(BG, MUTED, a2), 'mm')
    words = ['clone', 'commit', 'push', 'pull', 'branch', 'pull request', 'fork', 'revert', 'delete']
    cols = [TEAL, BLUE, BLUE, BLUE, PURPLE, PURPLE, ORANGE, GREEN, RED]
    f = F('monob', 22); ws = [tw(w, f) + 28 for w in words]; gap = 16
    x = 960 - (sum(ws) + gap * (len(ws) - 1)) / 2
    for i, w in enumerate(words):
        ai = eo(prog(t, 1.8 + i * 0.12, 2.2 + i * 0.12))
        chip(c, x + ws[i] / 2, 545, w, cols[i], ai, BG, DARK, 22); x += ws[i] + gap
    return c.A()

# ------------------------------------------------------------------ 1 git vs bitbucket
def s_gitbb(t):
    c = Cv(); header(c, t, '01', 'Git vs. Bitbucket', 'Two different things that work together')
    GC = (80, 190, 880, 540); BC = (1040, 190, 1840, 540)
    a1 = eo(prog(t, 0.5, 1.1)); a2 = eo(prog(t, 1.2, 1.8))
    panel(c, GC, a1)
    if a1 > 0:
        f = mix(BG, PANEL, a1)
        laptop_icon(c, 170, 280, mix(f, TEAL, a1), f, 2.0)
        text(c, 250, 282, 'Git', F('xb', 58), mix(f, TEXT, a1), 'lm')
        text(c, 360, 288, 'the tool', F('r', 26), mix(f, MUTED, a1), 'lm')
        for i, s in enumerate(['A free program that runs on your computer.', "It records every change to your project's files.",
                               'Works offline. Every command starts with `git`']):
            rich_block(c, 120, 400 + i * 44, s, 24, 740, mix(f, TEXT, a1), mix(f, TEAL, a1))
    panel(c, BC, a2)
    if a2 > 0:
        f = mix(BG, PANEL, a2)
        cloud_icon(c, 1130, 278, mix(f, BLUE, a2), 2.0)
        text(c, 1210, 282, 'Bitbucket', F('xb', 58), mix(f, TEXT, a2), 'lm')
        text(c, 1490, 288, 'the website', F('r', 26), mix(f, MUTED, a2), 'lm')
        for i, s in enumerate(['A website (made by Atlassian) that hosts Git repos.', "Your team's shared copy of the project lives here.",
                               'Adds pull requests, code review and Pipelines.']):
            rich_block(c, 1080, 400 + i * 44, s, 24, 740, mix(f, TEXT, a2), mix(f, TEAL, a2))
    pa = prog(t, 2.2, 2.8); pb = prog(t, 2.6, 3.2)
    arrow(c, 892, 330, 1028, 330, TEAL, 4, 16, pa); arrow(c, 1028, 410, 892, 410, BLUE, 4, 16, pb)
    text(c, 960, 302, 'push', F('monob', 21), mix(BG, TEAL, pa), 'mm'); text(c, 960, 440, 'pull', F('monob', 21), mix(BG, BLUE, pb), 'mm')
    # pipeline
    a3 = eo(prog(t, 4.6, 5.2))
    text(c, 80, 605, 'Where your work lives', F('b', 32), mix(BG, TEXT, a3), 'lm')
    text(c, 1840, 607, 'repo (repository) = a project folder + its full history', F('r', 23), mix(BG, MUTED, a3), 'rm')
    titles = ['Working directory', 'Staging area', 'Local repository', 'Bitbucket (remote)']
    subs = ['the files you edit', 'changes picked for the next save', 'history saved on your computer', 'the shared copy for the team']
    accs = [ORANGE, GREEN, BLUE, BLUE]
    for i in range(4):
        ai = eo(prog(t, 5.0 + i * 0.35, 5.5 + i * 0.35)); x0 = 80 + i * 460
        if ai <= 0: continue
        rrect(c, x0, 650, x0 + 380, 880, 18, fill=mix(BG, PANEL, ai), outline=mix(BG, mix(LINE, accs[i], 0.35), ai))
        f = mix(BG, PANEL, ai)
        text(c, x0 + 24, 690, titles[i], F('b', 26), mix(f, TEXT, ai), 'lm')
        text(c, x0 + 24, 724, subs[i], F('r', 20), mix(f, MUTED, ai), 'lm')
    cmds = ['add', 'commit', 'push']
    chip_t = [8.3, 9.6, 11.2, 12.8]
    for i in range(3):
        ai = eo(prog(t, 5.4 + i * 0.35, 5.9 + i * 0.35)); x0 = 80 + i * 460 + 380
        hot = prog(t, chip_t[i + 1] - 0.2, chip_t[i + 1] + 0.3) * (1 - prog(t, chip_t[i + 1] + 0.9, chip_t[i + 1] + 1.3))
        col = mix(mix(BG, MUTED, ai), TEAL, hot)
        arrow(c, x0 + 6, 800, x0 + 74, 800, col, 4, 14, ai)
        text(c, x0 + 40, 772, cmds[i], F('monob', 18), mix(BG, mix(TEAL, WHITE, hot), ai), 'mm')
    # file chip
    if t > chip_t[0]:
        cx = [270 + i * 460 for i in range(4)]; x = cx[0]; col = ORANGE
        for i in range(1, 4):
            u = ease(prog(t, chip_t[i], chip_t[i] + 0.8)); x = lerp(x, cx[i], u)
            col = mix(col, accs[i], u)
        chip(c, x, 820, 'index.html', col, eo(prog(t, chip_t[0], chip_t[0] + 0.4)), PANEL, DARK, 20)
    pa = eo(prog(t, 6.6, 7.4))
    if pa > 0:
        pc = mix(BG, BLUE, pa * 0.85)
        pts = [(1650, 884), (1650, 935), (270, 935)]
        polyline(c, pts, pc, 4); arrow(c, 270, 935, 270, 890, pc, 4, 14)
        text(c, 960, 968, 'git pull  — download your team\'s changes into your files', F('mono', 21), mix(BG, BLUE, pa), 'mm')
        u = prog(t, 14.0, 15.3)
        if 0 < u < 1:
            L1, L2, L3 = 51, 1380, 45; d = u * (L1 + L2 + L3)
            if d < L1: px, py = 1650, 884 + d
            elif d < L1 + L2: px, py = 1650 - (d - L1), 935
            else: px, py = 270, 935 - (d - L1 - L2)
            circle(c, px, py, 11, WHITE); circle(c, px, py, 7, BLUE)
    return c.A()

# ------------------------------------------------------------------ 2 commits/main
def s_commits(t):
    c = Cv(); header(c, t, '02', 'Commits and the main branch', "Your project's history is a chain of snapshots")
    xs = [300, 520, 740, 960, 1180]; y = 400
    ids = 'ABCDE'; msgs = ['Initial commit', 'Add homepage', 'Add styles', 'Fix nav bug', 'Add contact form']
    tim = [0.9 + i * 1.1 for i in range(5)]
    for i in range(1, 5): edge(c, xs[i - 1], y, xs[i], y, mix(BG, BLUE, 0.75), 5, prog(t, tim[i] - 0.35, tim[i]))
    ta = eo(prog(t, 6.0, 6.8))
    if ta > 0:
        curve_arrow(c, bez((1180, y), (1290, y), (1290, 520), (1400, 520), 40), mix(BG, PURPLE, ta * 0.8), 3, 12, ease(prog(t, 6.0, 6.8)), dotted=True)
        node(c, 1430, 520, PURPLE, ta * 0.8, BG, ghost=True)
        text(c, 1468, 520, 'branches grow off the trunk (later!)', F('r', 22), mix(BG, PURPLE, ta), 'lm')
    for i in range(5):
        node(c, xs[i], y, BLUE, eo(prog(t, tim[i], tim[i] + 0.35)), BG, label=HASH[ids[i]], msg=msgs[i])
    ma = eo(prog(t, tim[0], tim[0] + 0.4)); mx = move_x(t, xs, tim)
    tag(c, mx, y - 62, 'main', BLUE, ma, BG); tag(c, mx, y - 112, 'HEAD', YELLOW, ma, BG, DARK, 18)
    if ma > 0: line(c, mx, y - 95, mx, y - 83, mix(BG, YELLOW, ma), 3)
    aa = eo(prog(t, 5.6, 6.2))
    if aa > 0:
        arrow(c, 300, 540, 1180, 540, mix(BG, (70, 86, 115), aa), 3, 12)
        text(c, 300, 570, 'older', F('r', 20), mix(BG, MUTED, aa), 'lm'); text(c, 1180, 570, 'newer', F('r', 20), mix(BG, MUTED, aa), 'rm')
    cards = [('Commit', BLUE, 'A saved snapshot of your whole project, with a message, an author, a time and a unique ID (its hash) like `e3a1b02`'),
             ('main', BLUE, 'The default branch: the trunk of the tree that everyone builds on. Older repos call it `master`'),
             ('HEAD', YELLOW, 'Git’s “you are here” marker: the commit you have checked out right now. It usually points at a branch.')]
    for i, (ti, ac, s) in enumerate(cards):
        a = eo(prog(t, 6.6 + i * 1.4, 7.2 + i * 1.4)); x0 = 80 + i * 600
        if a <= 0: continue
        rrect(c, x0, 630, x0 + 560, 920, 20, fill=mix(BG, PANEL, a), outline=mix(BG, LINE, a))
        f = mix(BG, PANEL, a)
        text(c, x0 + 36, 680, ti, F('b', 32), mix(f, ac, a), 'lm')
        rich_block(c, x0 + 36, 750, s, 25, 490, mix(f, TEXT, a), mix(f, TEAL, a), 1.42)
    return c.A()

# ------------------------------------------------------------------ 3 clone
TS3 = TS(0.8); TS3.cmd('cd ~/projects')
CL_T = TS3.cmd('git clone https://bitbucket.org/myteam/website.git')
TS3.out("Cloning into 'website'...", 0.35); TS3.out('Receiving objects: 100% (128/128), done.', 0.9)
TS3.cmd('cd website'); TS3.cmd('git remote -v')
TS3.out('origin  https://bitbucket.org/myteam/website.git (fetch)'); TS3.out('origin  https://bitbucket.org/myteam/website.git (push)')

def s_clone(t):
    c = Cv(); header(c, t, '03', 'Clone — get your own copy', 'Download the whole repository to your computer')
    ra = eo(prog(t, 0.2, 0.7)); la = eo(prog(t, 0.4, 0.9))
    panel(c, REM, ra, 'Bitbucket', 'bitbucket.org/myteam/website', 'cloud')
    panel(c, LOC, la, 'Your computer', '~/projects' + ('/website' if t > CL_T + 1.5 else ''), 'laptop', TEAL)
    al = [eo(prog(t, 0.6 + i * 0.2, 0.9 + i * 0.2)) for i in range(3)]
    chain(c, RX[:3], GY, [BLUE] * 3, al, labels=[HASH[k] for k in 'ABC'])
    tag(c, RX[2], GY - 62, 'main', BLUE, al[2])
    # clone button
    pulse = prog(t, CL_T - 1.6, CL_T - 0.4) * (1 - prog(t, CL_T, CL_T + 0.4))
    if ra > 0:
        if pulse > 0: rrect(c, 735 - 8 * pulse, 222 - 8 * pulse, 865 + 8 * pulse, 278 + 8 * pulse, 16, outline=mix(PANEL, TEAL, pulse), w=3)
        rrect(c, 735, 222, 865, 278, 12, fill=mix(PANEL, BLUE, ra))
        text(c, 800, 251, 'Clone', F('sb', 22), mix(PANEL, WHITE, ra), 'mm')
        if pulse > 0: text(c, 800, 305, 'copy the URL', F('r', 18), mix(PANEL, TEAL, pulse), 'mm')
    nc = (1 - prog(t, CL_T, CL_T + 0.3)) * la
    if la > 0.99 and nc > 0: text(c, 1430, GY, 'No copy here yet', F('r', 26), mix(PANEL, MUTED, nc), 'mm')
    lal = []
    for i in range(3):
        st = CL_T + 0.25 + i * 0.2
        lal.append(eo(prog(t, st + 0.85, st + 1.05)))
    chain(c, LX[:3], GY, [BLUE] * 3, lal, labels=[HASH[k] for k in 'ABC'])
    ta = eo(prog(t, CL_T + 1.6, CL_T + 2.0))
    tag(c, LX[2], GY - 62, 'main', BLUE, ta); tag(c, LX[2], GY - 108, 'origin/main', ORANGE, ta, PANEL, DARK)
    if ta > 0: text(c, LX[2] + 105, GY - 108, '← Bitbucket’s main, as last seen', F('r', 18), mix(PANEL, MUTED, ta), 'lm')
    for i in range(3):
        st = CL_T + 0.25 + i * 0.2
        packet(c, (RX[i], GY), (LX[i], GY), prog(t, st, st + 0.85), HASH['ABC'[i]], BLUE, 150)
    terminal(c, TERM, t, TS3, eo(prog(t, 0.4, 0.9)))
    note(c, NOTE, t, CL_T + 1.0, 'What clone does', [
        'Copies every file and the full history to your computer.',
        'Do it once per project. Afterwards use `git pull` to update.',
        'Remembers where it came from, as `origin`',
        "Get the URL from Bitbucket's Clone button (HTTPS or SSH)."], TEAL, 21)
    return c.A()

# ------------------------------------------------------------------ 4 add/commit
TS4 = TS(1.6)
ST_T = TS4.cmd('git status'); TS4.out('On branch main'); TS4.out('Changes not staged for commit:')
TS4.out('        modified:   index.html', col=ORANGE); TS4.out('        modified:   style.css', 0.8, col=ORANGE)
AD_T = TS4.cmd('git add index.html style.css'); TS4.com('# or: git add .    (stages everything)', 0.8)
CM_T = TS4.cmd('git commit -m "Update homepage header"')
TS4.out('[main 4c2e9d1] Update homepage header', col=GREEN); TS4.out(' 2 files changed, 14 insertions(+), 3 deletions(-)')

def s_commit(t):
    c = Cv(); header(c, t, '04', 'Save your work: status → add → commit', 'Commits are saved on your computer first')
    boxes = [(80, 190, 640, 670), (680, 190, 1240, 670), (1280, 190, 1840, 670)]
    tl = [('1  Working directory', "the files you're editing", ORANGE), ('2  Staging area', 'changes chosen for the next commit', GREEN),
          ('3  Local repository', 'commits saved on your computer', BLUE)]
    for i, b in enumerate(boxes):
        a = eo(prog(t, 0.2 + i * 0.2, 0.7 + i * 0.2)); panel(c, b, a)
        if a > 0:
            f = mix(BG, PANEL, a)
            text(c, b[0] + 30, b[1] + 50, tl[i][0], F('b', 30), mix(f, tl[i][2], a), 'lm')
            text(c, b[0] + 30, b[1] + 92, tl[i][1], F('r', 21), mix(f, MUTED, a), 'lm')
    for i in range(2):
        a = eo(prog(t, 0.8, 1.2)); x = 640 + i * 600
        arrow(c, x + 4, 430, x + 36, 430, mix(BG, MUTED, a), 4, 12, a)
    xs = [1380, 1500, 1620, 1740]
    da = eo(prog(t, CM_T + 0.75, CM_T + 1.05))
    al = [eo(prog(t, 0.8 + i * 0.15, 1.1 + i * 0.15)) for i in range(3)] + [da]
    chain(c, xs, GY, [BLUE] * 3 + [GREEN], al, labels=[HASH[k] for k in 'ABCD'])
    mx = lerp(xs[2], xs[3], ease(prog(t, CM_T + 1.0, CM_T + 1.4)))
    tag(c, mx, GY - 62, 'main', BLUE, al[2])
    files = ['index.html', 'style.css']
    for i, fn in enumerate(files):
        ap = eo(prog(t, 0.9 + i * 0.3, 1.3 + i * 0.3))
        if ap <= 0: continue
        u1 = ease(prog(t, AD_T + 0.1, AD_T + 0.9)); u2 = ease(prog(t, CM_T + 0.1 + i * 0.1, CM_T + 0.85 + i * 0.1))
        x = lerp(360, 960, u1); y = 400 + i * 90
        x = lerp(x, xs[3], u2); y = lerp(y, GY, u2)
        col = mix(ORANGE, GREEN, u1)
        a = ap * (1 - prog(u2, 0.75, 1.0))
        if a <= 0: continue
        pu = prog(t, ST_T + 0.2, ST_T + 0.6) * (1 - prog(t, AD_T - 0.2, AD_T + 0.1))
        if pu > 0:
            w = tw(fn, F('monob', 20)) + 28
            rrect(c, x - w / 2 - 8, y - 27, x + w / 2 + 8, y + 27, 14, outline=mix(PANEL, ORANGE, pu), w=3)
        chip(c, x, y, fn, col, a, PANEL, DARK, 20)
        if u1 < 0.05: text(c, 360, y + 36, 'edited', F('r', 17), mix(PANEL, ORANGE, ap * (1 - u1 * 20)), 'mm')
    terminal(c, TERM, t, TS4, eo(prog(t, 0.6, 1.1)))
    note(c, NOTE, t, 2.0, 'The everyday loop', [
        '`git status` shows what changed. Run it often.',
        '`git add` picks what goes into the next snapshot.',
        '`git commit -m` saves it with a short message.',
        'Still only on YOUR computer until you push.'], GREEN, 21, 0.9)
    return c.A()

# ------------------------------------------------------------------ 5 push
TS5 = TS(1.0)
PU_T = TS5.cmd('git push origin main')
TS5.out('Enumerating objects: 7, done.', 0.3); TS5.out('Writing objects: 100% (4/4), 1.21 KiB', 0.5)
TS5.out('To bitbucket.org:myteam/website.git'); TS5.out('   9b1c3a0..4c2e9d1  main -> main', col=GREEN)

def s_push(t):
    c = Cv(); header(c, t, '05', 'Push — upload your commits', 'Send your new commits to Bitbucket so the team can see them')
    ra = eo(prog(t, 0.2, 0.7)); la = eo(prog(t, 0.3, 0.8))
    panel(c, REM, ra, 'Bitbucket', 'myteam/website', 'cloud'); panel(c, LOC, la, 'Your computer', '~/projects/website', 'laptop', TEAL)
    arr = PU_T + 0.2 + 1.1
    rd = eo(prog(t, arr, arr + 0.25))
    chain(c, RX[:4], GY, [BLUE] * 3 + [GREEN], [ra] * 3 + [rd], labels=[HASH[k] for k in 'ABCD'])
    tag(c, lerp(RX[2], RX[3], ease(prog(t, arr + 0.1, arr + 0.5))), GY - 62, 'main', BLUE, ra)
    chain(c, LX[:4], GY, [BLUE] * 3 + [GREEN], [la] * 4, labels=[HASH[k] for k in 'ABCD'])
    pul = (math.sin(t * 5) * 0.5 + 0.5) * (1 - prog(t, PU_T, PU_T + 0.3)) * la
    if pul > 0: circle(c, LX[3], GY, 30 + 6 * pul, mix(PANEL, GREEN, pul * 0.8), 2)
    text(c, LX[3], GY + 90, 'new!', F('sb', 20), mix(PANEL, GREEN, la * (1 - prog(t, arr, arr + 0.4))), 'mm')
    tag(c, LX[3], GY - 62, 'main', BLUE, la)
    u = ease(prog(t, arr + 0.3, arr + 0.8))
    tag(c, lerp(LX[2], LX[3], u), lerp(GY - 62, GY - 108, u), 'origin/main', ORANGE, la, PANEL, DARK)
    packet(c, (LX[3], GY), (RX[3], GY), prog(t, PU_T + 0.2, arr), HASH['D'], GREEN, 170)
    terminal(c, TERM, t, TS5, eo(prog(t, 0.5, 1.0)))
    note(c, NOTE, t, arr + 0.4, 'Push', [
        'Uploads your local commits to Bitbucket.',
        'New branch? First time use `git push -u origin <branch>`',
        'Rejected? Someone pushed first: run `git pull` then push again.',
        ], BLUE, 21, 0.8)
    return c.A()

# ------------------------------------------------------------------ 6 pull
TS6 = TS(3.0)
FE_T = TS6.cmd('git fetch'); TS6.out('From bitbucket.org:myteam/website')
TS6.out('   4c2e9d1..7a8f0e2  main -> origin/main', 0.4); TS6.com("# downloaded, but your files haven't changed yet", 1.2)
PL_T = TS6.cmd('git pull'); TS6.out('Updating 4c2e9d1..7a8f0e2'); TS6.out('Fast-forward')
TS6.out(' footer.html | 12 ++++++++++++', col=GREEN)

def s_pull(t):
    c = Cv(); header(c, t, '06', 'Pull — get your team’s changes', 'fetch downloads, merge combines — pull does both')
    ra = eo(prog(t, 0.2, 0.7)); la = eo(prog(t, 0.3, 0.8))
    panel(c, REM, ra, 'Bitbucket', 'myteam/website', 'cloud'); panel(c, LOC, la, 'Your computer', '~/projects/website', 'laptop', TEAL)
    sa = eo(prog(t, 0.9, 1.3)); ea = eo(prog(t, 1.6, 1.9))
    avatar(c, 150, 610, 'S', PINK, sa); text(c, 185, 610, 'Sam pushed “Add footer”', F('r', 22), mix(PANEL, TEXT, sa), 'lm')
    chain(c, RX[:5], GY, [BLUE] * 4 + [PINK], [ra] * 4 + [ea], labels=[HASH[k] for k in 'ABCDE'])
    tag(c, lerp(RX[3], RX[4], ease(prog(t, 1.8, 2.2))), GY - 62, 'main', BLUE, ra)
    arr = FE_T + 0.15 + 1.0
    ga = eo(prog(t, arr, arr + 0.25)); so = eo(prog(t, PL_T + 0.3, PL_T + 0.7))
    chain(c, LX[:4], GY, [BLUE] * 4, [la] * 4, labels=[HASH[k] for k in 'ABCD'])
    if ga > 0:
        if so < 1:
            edge(c, LX[3], GY, LX[4], GY, mix(PANEL, PINK, ga * 0.45 * (1 - so)), 3)
            node(c, LX[4], GY, PINK, ga * (1 - so), PANEL, ghost=True)
        if so > 0:
            edge(c, LX[3], GY, LX[4], GY, mix(PANEL, PINK, so * 0.8), 5); node(c, LX[4], GY, PINK, so, PANEL)
        text(c, LX[4], GY + 34, HASH['E'], F('mono', 18), mix(PANEL, MUTED, ga), 'ma')
    u = ease(prog(t, arr + 0.2, arr + 0.6)); um = ease(prog(t, PL_T + 0.5, PL_T + 0.9))
    tag(c, lerp(LX[3], LX[4], um), GY - 62, 'main', BLUE, la)
    tag(c, lerp(LX[3], LX[4], u), lerp(lerp(GY - 108, GY - 62, u), GY - 108, um), 'origin/main', ORANGE, la, PANEL, DARK)
    packet(c, (RX[4], GY), (LX[4], GY), prog(t, FE_T + 0.15, arr), HASH['E'], PINK, 170)
    terminal(c, TERM, t, TS6, eo(prog(t, 2.4, 2.9)))
    note(c, NOTE, t, FE_T + 1.4, 'Pull', [
        '`git fetch` downloads new commits without touching your files.',
        '`git pull` = fetch + merge into your current branch.',
        'Pull before you start work, and before you push.'], BLUE, 21, 0.9)
    return c.A()

# ------------------------------------------------------------------ 7 branches
TS7 = TS(0.8)
TS7.cmd('git branch'); TS7.out('* main', 0.6, col=GREEN)
SW_T = TS7.cmd('git switch -c feature/login'); TS7.out("Switched to a new branch 'feature/login'")
TS7.com('# older way: git checkout -b feature/login', 0.9)
F_T = TS7.cmd('git commit -am "Add login form"'); TS7.out('[feature/login 81d4c3e] Add login form', 0.6)
G_T = TS7.cmd('git commit -am "Validate password"'); TS7.out('[feature/login 5be92a7] Validate password', 0.6)
P7_T = TS7.cmd('git push -u origin feature/login')

def s_branch(t):
    c = Cv(); header(c, t, '07', 'Branches — work without breaking main', 'Each feature gets its own line of commits')
    BX = (80, 190, 1840, 670); a = eo(prog(t, 0.2, 0.7))
    panel(c, BX, a, 'Your computer', '~/projects/website', 'laptop', TEAL)
    MY, FY = 560, 370; xs = [200, 360, 520, 680, 840]
    chain(c, xs, MY, [BLUE] * 5, [a] * 5, labels=[HASH[k] for k in 'ABCDE'])
    fx, gx = 1100, 1340
    fa = eo(prog(t, F_T + 0.4, F_T + 0.7)); gaa = eo(prog(t, G_T + 0.4, G_T + 0.7))
    edge(c, xs[4], MY, fx, FY, mix(PANEL, PURPLE, 0.8), 5, ease(prog(t, F_T, F_T + 0.5)))
    edge(c, fx, FY, gx, FY, mix(PANEL, PURPLE, 0.8), 5, ease(prog(t, G_T, G_T + 0.5)))
    node(c, fx, FY, PURPLE, fa, label=HASH['F'], msg='Add login form'); node(c, gx, FY, PURPLE, gaa, label=HASH['G'], msg='Validate password')
    tag(c, xs[4], MY - 62, 'main', BLUE, a)
    ba = eo(prog(t, SW_T + 0.2, SW_T + 0.5))
    bx = lerp(lerp(xs[4], fx, ease(prog(t, F_T + 0.5, F_T + 0.9))), gx, ease(prog(t, G_T + 0.5, G_T + 0.9)))
    by = lerp(MY - 108, FY - 62, ease(prog(t, F_T + 0.5, F_T + 0.9)))
    w = tag(c, bx, by, 'feature/login', PURPLE, ba) or 0
    sw = ease(prog(t, SW_T + 0.3, SW_T + 0.7))
    hx = lerp(xs[4] - 76, bx - (tw('feature/login', F('sb', 20)) + 26) / 2 - 46, sw); hy = lerp(MY - 62, by, sw)
    tag(c, hx, hy, 'HEAD', YELLOW, a, PANEL, DARK, 18)
    pa = eo(prog(t, P7_T + 0.3, P7_T + 0.7))
    if pa > 0:
        cloud_icon(c, gx + 90, FY, mix(PANEL, TEAL, pa), 0.8)
        text(c, gx + 125, FY + 4, 'also on Bitbucket now', F('r', 22), mix(PANEL, TEAL, pa), 'lm')
    la = eo(prog(t, 1.0, 1.5))
    text(c, 1800, MY, 'main stays stable →', F('r', 20), mix(PANEL, MUTED, la), 'rm')
    terminal(c, TERM, t, TS7, eo(prog(t, 0.4, 0.9)))
    note(c, NOTE, t, 2.2, 'Branches', [
        'A branch is just a movable label on a commit.',
        'Name it by purpose, like `feature/...` or `bugfix/...`',
        'List them: `git branch` Switch back: `git switch main`'], PURPLE, 21, 1.0)
    return c.A()

# ------------------------------------------------------------------ 8 PR & merge
TS8 = TS(7.0)
TS8.cmd('git switch main'); TS8.out("Switched to branch 'main'", 0.4)
TS8.cmd('git pull'); TS8.out('Updating 7a8f0e2..c41d9e0'); TS8.out('Fast-forward', 0.6)
TS8.cmd('git branch -d feature/login'); TS8.out('Deleted branch feature/login (was 5be92a7).', col=GREEN)
MERGE_T = 5.2

def s_pr(t):
    c = Cv(); header(c, t, '08', 'Pull request → merge into main', 'Ask your team to review, then merge on Bitbucket')
    a = eo(prog(t, 0.2, 0.7)); b = eo(prog(t, 0.4, 0.9))
    panel(c, REM, a, 'Bitbucket', 'Pull requests', 'cloud'); panel(c, LOC, b, 'Bitbucket', 'commit graph', 'cloud')
    ca = eo(prog(t, 0.6, 1.1))
    if ca > 0:
        rrect(c, 110, 270, 870, 645, 16, fill=mix(PANEL, PANEL2, ca))
        f = mix(PANEL, PANEL2, ca)
        text(c, 140, 312, 'Pull request #42', F('b', 32), mix(f, TEXT, ca), 'lm')
        w1 = tag(c, 140 + 88, 366, 'feature/login', PURPLE, ca, f)
        text(c, 140 + 176 + 18, 366, '→', F('b', 28), mix(f, MUTED, ca), 'lm')
        tag(c, 140 + 176 + 60 + 34, 366, 'main', BLUE, ca, f)
        text(c, 140, 418, 'Adds a login form and password validation.', F('r', 22), mix(f, MUTED, ca), 'lm')
        text(c, 140, 468, 'Reviewers', F('sb', 21), mix(f, TEXT, ca), 'lm')
        for i, (L, col) in enumerate([('A', TEAL), ('J', ORANGE)]):
            x = 165 + i * 58; avatar(c, x, 515, L, col, ca, f)
            ok = eo(prog(t, 2.4 + i * 0.6, 2.7 + i * 0.6))
            if ok > 0:
                circle(c, x + 15, 530, 10 * ok, GREEN)
                polyline(c, [(x + 10, 530), (x + 14, 534), (x + 20, 526)], WHITE, 2)
        ap = eo(prog(t, 3.4, 3.8))
        text(c, 260, 515, '2 approvals', F('sb', 22), mix(f, GREEN, ap), 'lm')
        ck = eo(prog(t, 4.0, 4.3))
        rrect(c, 140, 572, 166, 598, 5, outline=mix(f, MUTED, ca), w=2)
        if ck > 0:
            rrect(c, 140, 572, 166, 598, 5, fill=mix(f, BLUE, ck))
            polyline(c, [(146, 585), (152, 591), (161, 579)], mix(BLUE, WHITE, ck), 3)
        text(c, 178, 586, 'Delete source branch after merging', F('r', 19), mix(f, TEXT, ca), 'lm')
        press = prog(t, MERGE_T - 0.4, MERGE_T - 0.2) * (1 - prog(t, MERGE_T - 0.2, MERGE_T))
        merged = prog(t, MERGE_T, MERGE_T + 0.2)
        bcol = mix(mix(GREEN, (40, 150, 80), press), PURPLE, merged); sh = press * 4
        rrect(c, 690 + sh, 565 + sh, 845 - sh, 610 - sh, 10, fill=mix(f, bcol, ca))
        text(c, 767, 588, 'Merged' if merged > 0.5 else 'Merge', F('sb', 22), mix(f, WHITE, ca), 'mm')
    MY, FY = 540, 380; dX, eX, fX, gX, mX = 1100, 1230, 1380, 1530, 1730
    mp = ease(prog(t, MERGE_T, MERGE_T + 0.6)); ma = eo(prog(t, MERGE_T + 0.5, MERGE_T + 0.8))
    edge(c, dX, MY, eX, MY, mix(PANEL, BLUE, b * 0.8), 5)
    edge(c, eX, MY, fX, FY, mix(PANEL, PURPLE, b * 0.8), 5); edge(c, fX, FY, gX, FY, mix(PANEL, PURPLE, b * 0.8), 5)
    edge(c, eX, MY, mX, MY, mix(PANEL, BLUE, 0.8), 5, mp); edge(c, gX, FY, mX, MY, mix(PANEL, PURPLE, 0.8), 5, mp)
    node(c, dX, MY, BLUE, b, label=HASH['D']); node(c, eX, MY, BLUE, b, label=HASH['E'])
    node(c, fX, FY, PURPLE, b, label=HASH['F']); node(c, gX, FY, PURPLE, b, label=HASH['G'])
    node(c, mX, MY, BLUE, ma, label=HASH['M'], msg='merge commit', sc=1.15)
    tag(c, lerp(eX, mX, ease(prog(t, MERGE_T + 0.7, MERGE_T + 1.1))), MY - 66, 'main', BLUE, b)
    fa = b * (1 - prog(t, MERGE_T + 1.2, MERGE_T + 1.7))
    tag(c, gX, FY - 62, 'feature/login', PURPLE, fa)
    terminal(c, TERM, t, TS8, eo(prog(t, 6.3, 6.8)))
    note(c, NOTE, t, 6.0, 'Pull requests (PRs)', [
        'A PR says: please review my branch, then merge it into main.',
        'Teammates comment and approve on Bitbucket.',
        'After merging, update your own main with `git pull`'], PURPLE, 21, 0.9)
    return c.A()

# ------------------------------------------------------------------ 9 fork vs clone
def s_fork(t):
    c = Cv(); header(c, t, '09', 'Fork vs. clone', 'Both make a copy — the difference is WHERE the copy lives')
    LB = (80, 190, 900, 770); RB = (1020, 190, 1840, 770)
    la = eo(prog(t, 0.3, 0.8)); ra = eo(prog(t, 4.3, 4.8))
    for box, a, ttl, sub, acc in [(LB, la, 'CLONE', 'a copy on your computer', TEAL), (RB, ra, 'FORK', 'a copy in YOUR Bitbucket account', PURPLE)]:
        panel(c, box, a)
        if a > 0:
            f = mix(BG, PANEL, a)
            text(c, box[0] + 30, box[1] + 50, ttl, F('xb', 38), mix(f, acc, a), 'lm')
            text(c, box[0] + 30 + tw(ttl, F('xb', 38)) + 18, box[1] + 54, sub, F('r', 24), mix(f, MUTED, a), 'lm')
    def cloud_at(x, y, a, lab, sub, col=BLUE):
        if a <= 0: return
        cloud_icon(c, x, y, mix(PANEL, col, a), 2.3)
        text(c, x, y + 62, lab, F('monob', 21), mix(PANEL, TEXT, a), 'mm'); text(c, x, y + 90, sub, F('r', 19), mix(PANEL, MUTED, a), 'mm')
    def laptop_at(x, y, a):
        if a <= 0: return
        laptop_icon(c, x, y, mix(PANEL, MUTED, a), PANEL, 2.2)
        text(c, x, y + 66, 'your computer', F('r', 20), mix(PANEL, MUTED, a), 'mm')
    # left
    cloud_at(490, 320, eo(prog(t, 0.6, 1.0)), 'myteam/website', 'on Bitbucket')
    laptop_at(490, 600, eo(prog(t, 0.9, 1.3)))
    p1 = ease(prog(t, 1.4, 2.2)); p2 = ease(prog(t, 2.8, 3.6))
    arrow(c, 455, 450, 455, 545, TEAL, 5, 16, p1); arrow(c, 525, 545, 525, 450, BLUE, 5, 16, p2)
    if p1 > 0: text(c, 440, 497, 'git clone', F('monob', 21), mix(PANEL, TEAL, p1), 'rm')
    if p2 > 0: text(c, 542, 487, 'git push', F('monob', 21), mix(PANEL, BLUE, p2), 'lm')
    if p2 > 0: text(c, 542, 513, '(team members)', F('r', 17), mix(PANEL, MUTED, p2), 'lm')
    tl = eo(prog(t, 3.6, 4.0))
    if tl > 0: text(c, 110, 735, "On the team? Just clone it.", F('r', 21), mix(PANEL, MUTED, tl * la), 'lm')
    # right
    cloud_at(1200, 320, eo(prog(t, 4.7, 5.1)), 'opensource/tool', 'the original')
    q1 = ease(prog(t, 5.4, 6.3))
    arrow(c, 1290, 320, 1570, 320, PURPLE, 5, 16, q1)
    if q1 > 0: text(c, 1430, 292, 'Fork button', F('sb', 21), mix(PANEL, PURPLE, q1), 'mm')
    cloud_at(1660, 320, eo(prog(t, 6.2, 6.6)), 'you/tool', 'your fork', PURPLE)
    laptop_at(1660, 600, eo(prog(t, 6.8, 7.2)))
    q2 = ease(prog(t, 7.3, 8.0)); q3 = ease(prog(t, 8.3, 9.0))
    arrow(c, 1625, 450, 1625, 545, TEAL, 5, 16, q2); arrow(c, 1695, 545, 1695, 450, BLUE, 5, 16, q3)
    if q3 > 0: text(c, 1714, 482, 'git push', F('monob', 21), mix(PANEL, BLUE, q3), 'lm')
    if q2 > 0: text(c, 1714, 516, 'git clone', F('monob', 21), mix(PANEL, TEAL, q2), 'lm')
    q4 = ease(prog(t, 9.4, 10.4))
    if q4 > 0:
        curve_arrow(c, bez((1560, 470), (1480, 590), (1300, 590), (1230, 470), 60), PURPLE, 4, 16, q4, dotted=True)
        text(c, 1395, 620, 'pull request', F('sb', 23), mix(PANEL, PURPLE, q4), 'mm')
    tp = eo(prog(t, 10.2, 10.7)) * ra
    if tp > 0: rich_block(c, 1050, 716, 'Keep it updated: `git remote add upstream <url>` then `git pull upstream main`', 19, 770, mix(PANEL, MUTED, tp), mix(PANEL, TEAL, tp), 1.35)
    # table
    rows = [('', 'Clone', 'Fork'), ('Copy lives on', 'your computer', 'your Bitbucket account (on the server)'),
            ('How', '`git clone <url>`', 'Fork button on Bitbucket, then clone your fork'),
            ('Use it when', "you're on the team and can push", "you can't push to the original"),
            ('Send changes back', '`git push` + a pull request', 'a pull request from your fork')]
    ta = eo(prog(t, 11.0, 11.5))
    if ta > 0:
        rrect(c, 80, 790, 1840, 1022, 18, fill=mix(BG, PANEL, ta), outline=mix(BG, LINE, ta))
        f = mix(BG, PANEL, ta)
        for i, (k, v1, v2) in enumerate(rows):
            ai = eo(prog(t, 11.2 + i * 0.5, 11.6 + i * 0.5)) * ta; y = 826 + i * 42
            if i == 0:
                text(c, 600, y, v1, F('b', 24), mix(f, TEAL, ai), 'lm'); text(c, 1170, y, v2, F('b', 24), mix(f, PURPLE, ai), 'lm'); continue
            line(c, 110, y - 21, 1810, y - 21, mix(f, LINE, ai), 1)
            text(c, 110, y, k, F('sb', 22), mix(f, MUTED, ai), 'lm')
            rich_block(c, 600, y + 8, v1, 22, 540, mix(f, TEXT, ai), mix(f, TEAL, ai))
            rich_block(c, 1170, y + 8, v2, 22, 640, mix(f, TEXT, ai), mix(f, TEAL, ai))
    return c.A()

# ------------------------------------------------------------------ 10 revert
TS10 = TS(0.8)
TS10.cmd('git log --oneline'); TS10.out('3f9a2b7 (HEAD -> main) Broke checkout', col=RED)
TS10.out('9b1c3a0 Add tests'); TS10.out('51c7d9e Add homepage', 0.7)
RV_T = TS10.cmd('git revert 3f9a2b7'); TS10.out('[main 6d0e8f4] Revert "Broke checkout"', 0.6, col=GREEN)
TS10.cmd('git push', 1.6); TS10.com('# compare: rewriting history (careful!)', 0.7)
RS_T = TS10.cmd('git reset --hard HEAD~1'); TS10.out('HEAD is now at 9b1c3a0 Add tests', col=ORANGE)

def s_revert(t):
    c = Cv(); header(c, t, '10', 'Undo safely: revert (vs. reset)', 'Made a bad commit? Undo it without rewriting history')
    TP = (80, 190, 1180, 430); BP = (80, 450, 1180, 680)
    a = eo(prog(t, 0.2, 0.7)); b = eo(prog(t, 0.4, 0.9))
    panel(c, TP, a, 'git revert', 'safe — adds a new commit that undoes the bad one', None)
    panel(c, BP, b, 'git reset --hard', 'rewrites history — careful!', None)
    xs = [190, 330, 470, 610]; y1 = 350
    chain(c, xs, y1, [BLUE] * 3 + [RED], [a] * 4, labels=['51c7d9e', '...', '9b1c3a0', '3f9a2b7'])
    text(c, 610, y1 + 62, 'Broke checkout', F('sb', 18), mix(PANEL, RED, a), 'mm')
    rp = ease(prog(t, RV_T + 0.1, RV_T + 0.5)); ra = eo(prog(t, RV_T + 0.4, RV_T + 0.7))
    rX = 900
    edge(c, 610, y1, rX, y1, mix(PANEL, GREEN, 0.8), 5, rp)
    node(c, rX, y1, GREEN, ra, label='6d0e8f4')
    text(c, rX, y1 + 62, 'Revert \u201cBroke checkout\u201d', F('sb', 18), mix(PANEL, GREEN, ra), 'mm')
    tag(c, lerp(610, rX, ease(prog(t, RV_T + 0.6, RV_T + 1.0))) + 90, y1, 'main', BLUE, a)
    ua = ease(prog(t, RV_T + 0.9, RV_T + 1.6))
    if ua > 0:
        curve_arrow(c, bez((rX - 8, y1 - 26), (rX - 50, y1 - 78), (660, y1 - 78), (618, y1 - 28), 40), GREEN, 3, 12, ua, dotted=True)
        text(c, 755, y1 - 36, 'cancels it out', F('sb', 17), mix(PANEL, GREEN, ua), 'mm')
    y2 = 600
    rs = ease(prog(t, RS_T + 0.2, RS_T + 0.8))
    chain(c, xs[:3], y2, [BLUE] * 3, [b] * 3, labels=['51c7d9e', '...', '9b1c3a0'])
    da = b * (1 - rs * 0.75)
    edge(c, 470, y2, 610, y2, mix(PANEL, RED, da * 0.8), 5)
    node(c, 610, y2, RED, da, label='3f9a2b7')
    if rs > 0:
        k = 16 * rs
        line(c, 610 - k, y2 - k, 610 + k, y2 + k, mix(PANEL, RED, rs), 5); line(c, 610 - k, y2 + k, 610 + k, y2 - k, mix(PANEL, RED, rs), 5)
        text(c, 690, y2, 'commit erased from history', F('sb', 20), mix(PANEL, RED, rs), 'lm')
    tag(c, lerp(610, 470, rs) + 90 * (1 - rs) + 0 * rs, y2 - 56 if rs > 0 else y2 - 56, 'main', BLUE, b)
    terminal(c, TERM, t, TS10, eo(prog(t, 0.5, 1.0)))
    note(c, (1220, 190, 1840, 1020), t, 2.4, 'Undo cheat sheet', [
        '## git revert <hash>', 'Makes a NEW commit that cancels an old one.', 'History is kept, so it’s safe on shared branches like main.',
        '## git reset --hard <where>', 'Moves the branch back and throws commits away.', 'Only for commits you have NOT pushed yet.',
        '## Other undos', '`git restore <file>` drops uncommitted edits.', '`git restore --staged <file>` un-adds a file.',
        '`git commit --amend` fixes the last commit (before pushing).'], GREEN, 22, 0.75)
    return c.A()

# ------------------------------------------------------------------ 11 delete
def s_delete(t):
    c = Cv(); header(c, t, '11', 'Deleting things', 'Branches, files, and whole repositories')
    boxes = [(80, 190, 940, 595), (980, 190, 1840, 595), (80, 615, 940, 1020), (980, 615, 1840, 1020)]
    cards = [('Delete a local branch', ['git branch -d feature/login'], BLUE,
              '`-d` refuses if the branch isn’t merged yet. `-D` forces the delete.'),
             ('Delete a branch on Bitbucket', ['git push origin --delete feature/login'], PURPLE,
              'Or tick “Delete source branch” when you merge the pull request.'),
             ('Delete a file', ['git rm old-styles.css', 'git commit -m "Remove old styles"'], ORANGE,
              'Removes the file and stages that change. Push to share it.'),
             ('Delete the whole repository', ['Repository settings → Delete repository'], RED,
              'Done on the Bitbucket website (admins only). Permanent for everyone; your local clone stays on your disk.')]
    for i, (b, (ttl, cmds, acc, foot)) in enumerate(zip(boxes, cards)):
        ti = 0.6 + i * 3.9; a = eo(prog(t, ti - 0.3, ti + 0.2))
        if a <= 0: continue
        x0, y0, x1, y1 = b
        rrect(c, x0, y0, x1, y1, 20, fill=mix(BG, PANEL, a), outline=mix(BG, mix(LINE, acc, 0.4), a))
        f = mix(BG, PANEL, a)
        circle(c, x0 + 48, y0 + 52, 22, mix(f, acc, a)); text(c, x0 + 48, y0 + 53, str(i + 1), F('b', 22), mix(f, WHITE, a), 'mm')
        text(c, x0 + 86, y0 + 52, ttl, F('b', 30), mix(f, TEXT, a), 'lm')
        bh = 30 + 40 * len(cmds)
        rrect(c, x0 + 30, y0 + 96, x1 - 30, y0 + 96 + bh, 12, fill=mix(f, TERMBG, a))
        tt = ti + 0.4; done = tt
        for j, cm in enumerate(cmds):
            n = int(max(0, t - tt) * CPS); yy = y0 + 96 + 44 + j * 40
            pre = '' if i == 3 else '$ '
            if pre: text(c, x0 + 52, yy, pre, F('monob', 23), mix(TERMBG, GREEN, a), 'ls')
            text(c, x0 + 52 + tw(pre, F('monob', 23)), yy, cm[:n], F('monob' if i == 3 else 'mono', 23), mix(TERMBG, TEXT, a), 'ls')
            tt += len(cm) / CPS + 0.4; done = tt
        k = eo(prog(t, done, done + 0.6)); vy = y0 + 96 + bh + 62
        if i in (0, 1):
            vx = x0 + 60
            if i == 1:
                cloud_icon(c, vx + 10, vy, mix(f, BLUE, a), 1.0); vx += 60
            w = tag(c, vx + 40, vy, 'main', BLUE, a, f)
            fx = vx + 40 + 40 + 100
            sc = 1 - k * 0.3
            tag(c, fx, vy, 'feature/login', PURPLE, a * (1 - k), f)
            if k > 0:
                line(c, fx - 80, vy, fx - 80 + 160 * min(1, k * 1.5), vy, mix(f, RED, a * (1 - prog(k, 0.6, 1))), 4)
                text(c, fx + 110, vy, 'deleted', F('sb', 22), mix(f, RED, k), 'lm')
        elif i == 2:
            chip(c, x0 + 120, vy, 'index.html', BLUE, a, f, DARK, 20)
            k1 = eo(prog(t, ti + 0.4 + len(cmds[0]) / CPS, ti + 0.9 + len(cmds[0]) / CPS))
            chip(c, x0 + 330, vy, 'old-styles.css', ORANGE, a * (1 - k1), f, DARK, 20)
            if k1 > 0: text(c, x0 + 470, vy, 'removed', F('sb', 22), mix(f, RED, k1), 'lm')
        else:
            cloud_icon(c, x0 + 80, vy, mix(f, BLUE, a * (1 - k * 0.7)), 1.1)
            if k > 0:
                kk = 14 * k
                line(c, x0 + 80 - kk, vy - kk + 4, x0 + 80 + kk, vy + kk + 4, mix(f, RED, k), 5)
                line(c, x0 + 80 - kk, vy + kk + 4, x0 + 80 + kk, vy - kk + 4, mix(f, RED, k), 5)
            text(c, x0 + 130, vy, '⚠', F('sym', 26), mix(f, RED, k), 'lm')
            text(c, x0 + 166, vy, 'Can’t be undone. Back up anything you need first.', F('sb', 22), mix(f, RED, k), 'lm')
        rich_block(c, x0 + 32, y1 - 52 if i != 3 else y1 - 66, foot, 21, x1 - x0 - 64, mix(f, MUTED, a), mix(f, TEAL, a), 1.35)
    return c.A()

# ------------------------------------------------------------------ 12 conflicts
TS12 = TS(0.8)
MG_T = TS12.cmd('git merge feature/greeting'); TS12.out('Auto-merging index.html')
TS12.out('CONFLICT (content): Merge conflict in index.html', col=RED)
TS12.out('Automatic merge failed; fix conflicts and then commit.', 4.6, col=RED)
GA_T = TS12.cmd('git add index.html')
GC_T = TS12.cmd('git commit -m "Merge feature/greeting"'); TS12.out('[main 2e7b1aa] Merge feature/greeting', col=GREEN)

def code_lines(c, lines, a, x, y0, lh, bgc):
    nf = F('mono', 18); cf = F('mono', 24)
    tints = {'mark': (90, 40, 55), 'ours': (30, 70, 50), 'theirs': (30, 55, 95)}
    for i, (s, k) in enumerate(lines):
        y = y0 + i * lh
        if k in tints: rrect(c, x - 60, y - lh * 0.72, 1040, y + lh * 0.28, 4, fill=mix(bgc, tints[k], a))
    for i, (s, k) in enumerate(lines):
        y = y0 + i * lh
        text(c, x - 18, y, str(10 + i), nf, mix(bgc, (90, 104, 130), a), 'rs')
        col = {'mark': (255, 140, 150), 'ours': (150, 240, 180), 'theirs': (150, 200, 255)}.get(k, TEXT)
        text(c, x, y, s, cf, mix(bgc, col, a), 'ls')

def s_conflict(t):
    c = Cv(); header(c, t, '12', 'Merge conflicts (don’t panic)', 'When two branches change the same line, Git asks you to choose')
    E = (80, 190, 1060, 670); a = eo(prog(t, 0.2, 0.7))
    panel(c, E, a)
    ed = mix(BG, PANEL, a)
    if a > 0:
        rrect(c, 100, 206, 290, 246, 10, fill=mix(ed, PANEL2, a)); text(c, 195, 227, 'index.html', F('sb', 20), mix(ed, TEXT, a), 'mm')
    pre = [('<body>', 'n'), ('  <header>', 'n'), ('    <h1>Welcome!</h1>', 'n'), ('  </header>', 'n'), ('</body>', 'n')]
    con = [('<body>', 'n'), ('  <header>', 'n'), ('<<<<<<< HEAD', 'mark'), ('    <h1>Welcome!</h1>', 'ours'), ('=======', 'mark'),
           ('    <h1>Hello there!</h1>', 'theirs'), ('>>>>>>> feature/greeting', 'mark'), ('  </header>', 'n'), ('</body>', 'n')]
    res = [('<body>', 'n'), ('  <header>', 'n'), ('    <h1>Welcome, friend!</h1>', 'ours'), ('  </header>', 'n'), ('</body>', 'n')]
    ct = MG_T + 0.7; rt = MG_T + 4.2
    k1 = ease(prog(t, ct, ct + 0.4)); k2 = ease(prog(t, rt, rt + 0.6))
    code_lines(c, pre, a * (1 - k1), 170, 300, 42, ed)
    code_lines(c, con, a * k1 * (1 - k2), 170, 300, 42, ed)
    code_lines(c, res, a * k2, 170, 300, 42, ed)
    an = k1 * (1 - k2) * eo(prog(t, ct + 0.5, ct + 0.9))
    text(c, 700, 300 + 3 * 42, '← your version (main)', F('sb', 20), mix(ed, (150, 240, 180), an), 'ls')
    text(c, 700, 300 + 5 * 42, '← incoming version', F('sb', 20), mix(ed, (150, 200, 255), an), 'ls')
    ok = eo(prog(t, rt + 0.6, rt + 1.0))
    text(c, 720, 300 + 2 * 42, '← you decide what stays', F('sb', 20), mix(ed, (150, 240, 180), ok * a), 'ls')
    SP = (1100, 190, 1840, 670); b = eo(prog(t, 0.4, 0.9)); panel(c, SP, b, 'How to fix it')
    steps = ['Git stops and marks the clash in the file', 'Edit it: keep the line you want (or mix both)',
             'Delete the <<<<<<< ======= >>>>>>> lines', 'git add the file, then git commit']
    st = [ct, rt - 1.4, rt, GA_T - 0.4]
    for i, s in enumerate(steps):
        on = prog(t, st[i], st[i] + 0.3); off = prog(t, st[i + 1], st[i + 1] + 0.3) if i < 3 else prog(t, GC_T + 1.0, GC_T + 1.4)
        hot = on * (1 - off); y = 300 + i * 92; f = mix(BG, PANEL, b)
        if hot > 0: rrect(c, 1120, y - 38, 1820, y + 38, 14, fill=mix(f, PANEL2, hot))
        circle(c, 1158, y, 20, mix(f, mix(LINE, BLUE, on), b))
        text(c, 1158, y + 1, str(i + 1), F('b', 20), mix(f, WHITE, b), 'mm')
        rich_block(c, 1196, y + 8, s, 22, 600, mix(f, mix(MUTED, TEXT, on), b), TEAL)
    terminal(c, TERM, t, TS12, eo(prog(t, 0.4, 0.9)))
    note(c, NOTE, t, GC_T + 0.4, 'Tips', [
        'Pull often and keep branches small: fewer conflicts.',
        'Bitbucket flags conflicts in the pull request too.',
        'Changed your mind? `git merge --abort`'], ORANGE, 21, 0.7)
    return c.A()

# ------------------------------------------------------------------ 13 extras
EXTRAS = [
    (['git stash', 'git stash pop'], 'Park unfinished work', 'Shelves uncommitted changes so you can switch branches, then brings them back.', TEAL),
    (['git log --oneline --graph'], 'See the tree', 'Draws your commits and branches right in the terminal.', BLUE),
    (['git diff'], 'What exactly changed?', 'Shows line-by-line edits before you add or commit.', BLUE),
    (['.gitignore'], 'Files Git should skip', 'A list of files Git never tracks, like `node_modules/` or a `.env` file holding passwords.', ORANGE),
    (['git commit --amend'], 'Fix the last commit', 'Change its message or add a forgotten file. Only before you push.', GREEN),
    (['git tag v1.0', 'git push --tags'], 'Mark a release', 'A permanent bookmark on a commit, like a version number.', PURPLE),
    (['API token', 'SSH key'], 'Signing in from Git', "Bitbucket won't take your account password for Git, and app passwords were retired in 2026. Use an API token or an SSH key.", YELLOW),
    (['bitbucket-pipelines.yml'], 'Pipelines (CI/CD)', 'Add this file and Bitbucket can build, test or deploy every push automatically.', PINK)]

def s_extras(t):
    c = Cv(); header(c, t, '13', 'Things you might not know yet', 'Small tools that save a lot of pain')
    cw = (1760 - 3 * 28) / 4; ch = (820 - 28) / 2
    for i, (cmds, ttl, desc, acc) in enumerate(EXTRAS):
        a = eo(prog(t, 0.6 + i * 0.9, 1.1 + i * 0.9))
        if a <= 0: continue
        x0 = 80 + (i % 4) * (cw + 28); y0 = 190 + (i // 4) * (ch + 28); dy = (1 - a) * 20
        y0 += dy; x1 = x0 + cw; y1 = y0 + ch
        rrect(c, x0, y0, x1, y1, 20, fill=mix(BG, PANEL, a), outline=mix(BG, LINE, a))
        f = mix(BG, PANEL, a)
        rrect(c, x0 + 28, y0 + 24, x0 + 88, y0 + 30, 3, fill=mix(f, acc, a))
        for j, cm in enumerate(cmds):
            text(c, x0 + 28, y0 + 80 + j * 36, cm, F('monob', 22), mix(f, acc, a), 'ls')
        yt = y0 + 80 + len(cmds) * 36 + 30
        text(c, x0 + 28, yt, ttl, F('b', 26), mix(f, TEXT, a), 'ls')
        rich_block(c, x0 + 28, yt + 42, desc, 21, cw - 56, mix(f, MUTED, a), mix(f, TEAL, a), 1.4)
    return c.A()

# ------------------------------------------------------------------ 14 cheat sheet
CHEAT = [('Start', TEAL, [('git clone <url>', 'copy a repo from Bitbucket'), ('git init', 'turn a folder into a new repo'), ('git remote -v', 'see where it pushes and pulls')]),
         ('Save', GREEN, [('git status', 'what changed?'), ('git add <file>', 'stage it for the next commit'), ('git commit -m "msg"', 'save a snapshot')]),
         ('Sync', BLUE, [('git fetch', 'download, don’t change files'), ('git pull', 'download + merge'), ('git push', 'upload your commits')]),
         ('Branch', PURPLE, [('git branch', 'list branches'), ('git switch -c <name>', 'create a branch and switch to it'), ('git merge <name>', 'combine a branch into this one')]),
         ('Undo', YELLOW, [('git revert <hash>', 'safe undo (new commit)'), ('git restore <file>', 'drop uncommitted edits'), ('git reset --hard', 'rewrites history: unpushed only!')]),
         ('Delete', RED, [('git branch -d <name>', 'delete a local branch'), ('git push origin --delete <name>', 'delete a branch on Bitbucket'), ('git rm <file>', 'delete a file and stage it')])]

def s_cheat(t):
    c = Cv(); header(c, t, '14', 'Cheat sheet', 'Pause here — or take a screenshot')
    flow = [('git pull', BLUE), ('git switch -c', PURPLE), ('edit files', ORANGE), ('git add', GREEN), ('git commit', GREEN),
            ('git push', BLUE), ('pull request', PURPLE), ('merge', PURPLE)]
    a0 = eo(prog(t, 0.5, 1.0))
    text(c, 80, 250, 'A typical day:', F('b', 26), mix(BG, TEXT, a0), 'lm')
    f = F('monob', 20); x = 300
    for i, (s, col) in enumerate(flow):
        ai = eo(prog(t, 0.8 + i * 0.25, 1.1 + i * 0.25)); w = tw(s, f) + 28
        chip(c, x + w / 2, 250, s, col, ai, BG, DARK, 20); x += w
        if i < len(flow) - 1:
            arrow(c, x + 8, 250, x + 36, 250, mix(BG, MUTED, ai), 3, 10, ai); x += 44
    cw = (1760 - 56) / 3; ch = (690 - 28) / 2
    for i, (ttl, acc, items) in enumerate(CHEAT):
        a = eo(prog(t, 2.6 + i * 0.45, 3.1 + i * 0.45))
        if a <= 0: continue
        x0 = 80 + (i % 3) * (cw + 28); y0 = 320 + (i // 3) * (ch + 28)
        rrect(c, x0, y0, x0 + cw, y0 + ch, 20, fill=mix(BG, PANEL, a), outline=mix(BG, LINE, a))
        fc = mix(BG, PANEL, a)
        text(c, x0 + 30, y0 + 44, ttl, F('b', 28), mix(fc, acc, a), 'lm')
        for j, (cm, d) in enumerate(items):
            y = y0 + 110 + j * 76
            text(c, x0 + 30, y, cm, F('monob', 22), mix(fc, TEAL, a), 'ls')
            text(c, x0 + 30, y + 30, d, F('r', 20), mix(fc, MUTED, a), 'ls')
    return c.A()

SCENES = [(s_title, 7), (s_gitbb, 16), (s_commits, 15), (s_clone, 14), (s_commit, 16), (s_push, 13), (s_pull, 15),
          (s_branch, 16), (s_pr, 16), (s_fork, 18), (s_revert, 17), (s_delete, 17), (s_conflict, 15), (s_extras, 16), (s_cheat, 16)]

def check():
    for name, ts, dur in [('clone', TS3, 14), ('commit', TS4, 16), ('push', TS5, 13), ('pull', TS6, 15), ('branch', TS7, 16),
                          ('pr', TS8, 16), ('revert', TS10, 17), ('conflict', TS12, 15)]:
        print(name, 'terminal ends', round(ts.t, 2), 'of', dur)
