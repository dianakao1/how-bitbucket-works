# How Bitbucket Works

An animated explainer video (3:47, 1080p) on Git and Bitbucket:
clone, commit, push, pull, branches, pull requests, fork vs. clone,
revert vs. reset, deleting things, merge conflicts, and a cheat sheet.

▶ **[how-bitbucket-works.mp4](how-bitbucket-works.mp4)**

## Chapters

| Time | Chapter |
|------|---------|
| 0:00 | Intro |
| 0:07 | Git vs. Bitbucket |
| 0:23 | Commits and the main branch |
| 0:38 | Clone |
| 0:52 | Save your work: status, add, commit |
| 1:08 | Push |
| 1:21 | Pull |
| 1:36 | Branches |
| 1:52 | Pull request and merge |
| 2:08 | Fork vs. clone |
| 2:26 | Undo: revert vs. reset |
| 2:43 | Deleting things |
| 3:00 | Merge conflicts |
| 3:15 | Things you might not know yet |
| 3:31 | Cheat sheet |

The chapters are also embedded in the MP4 (VLC, QuickTime, IINA).

## Rebuilding the video

The video is drawn frame by frame in Python (Pillow + OpenCV) and encoded with ffmpeg.

```
cd src
python3 render.py render        # renders each scene to out/
python3 render.py still 3@10    # preview scene 3 at 10 s
```
